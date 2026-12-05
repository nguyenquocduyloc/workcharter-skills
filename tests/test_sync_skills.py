from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from sync_skills import (  # noqa: E402
    COMPATIBILITY, EXCLUDE, OPENAI_POLICY, generate, main, snapshot, source_files, sync, transform,
)


def skill(name="example", extra=b"", newline=b"\n"):
    data = b"---\nname: " + name.encode() + b"\ndescription: Do useful work.\n" + extra + b"---\n# Body\n\nKeep every byte.\n"
    return data.replace(b"\n", newline)


class TransformTests(unittest.TestCase):
    def test_unmarked_skill_is_byte_identical(self):
        original = skill(extra=b"# Keep this comment.\nmetadata:\n  author: 'Someone'\n")
        self.assertEqual(transform(original), (original, False))

    def test_owner_only_guard_is_inserted_without_reserializing(self):
        original = skill(extra=b"metadata:\n  invocation: 'user' # Keep this comment.\n")
        expected = original.replace(b"\n---\n# Body", b"\ndisable-model-invocation: true\n---\n# Body")
        self.assertEqual(transform(original), (expected, True))

    def test_tracker_compatibility_preserves_metadata_and_body(self):
        original = skill(extra=b"metadata:\n  requires: work-tracker\n")
        converted, owner = transform(original)
        addition = b"compatibility: " + COMPATIBILITY.encode() + b"\n"
        self.assertEqual(converted.replace(addition, b"", 1), original)
        self.assertLessEqual(len(COMPATIBILITY), 500)
        self.assertFalse(owner)

    def test_both_markers_and_crlf(self):
        original = skill(extra=b'metadata:\n  invocation: "user"\n  requires: work-tracker\n', newline=b"\r\n")
        converted, owner = transform(original)
        additions = b"disable-model-invocation: true\r\ncompatibility: " + COMPATIBILITY.encode() + b"\r\n"
        self.assertEqual(converted.replace(additions, b"", 1), original)
        self.assertTrue(owner)

    def test_markers_in_body_or_other_fields_do_not_trigger(self):
        original = skill(extra=b"invocation: user\n") + b"metadata:\n  requires: work-tracker\n"
        self.assertEqual(transform(original), (original, False))

    def test_conflicting_additions_fail_instead_of_overwriting(self):
        for extra in (b"compatibility: Existing requirement\nmetadata:\n  requires: work-tracker\n",
                      b"disable-model-invocation: false\nmetadata:\n  invocation: user\n"):
            with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, "upstream already declares"):
                transform(skill(extra=extra))

    def test_unrecognized_metadata_syntax_fails_closed(self):
        for extra in (b"metadata: {invocation: user}\n", b"metadata:\n  invocation: [user]\n",
                      b"metadata:\n  invocation: user\n  invocation: user\n",
                      b"'metadata':\n  invocation: user\n", b"metadata :\n  invocation: user\n"):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                transform(skill(extra=extra))

    def test_exclude_list_and_all_support_files(self):
        files = {
            "example/SKILL.md": (skill(), False),
            "example/references/nested/detail.md": (b"reference\r\n", False),
            "example/assets/binary.dat": (b"\x00\xff", False),
            "example/scripts/run": (b"#!/bin/sh\nexit 0\n", True),
            "tailor-template/SKILL.md": (skill("tailor-template"), False),
            "new-upstream-skill/SKILL.md": (skill("new-upstream-skill"), False),
        }
        output, names = generate(files)
        self.assertEqual(EXCLUDE, ("tailor-template",))
        self.assertEqual(names, ["example", "new-upstream-skill"])
        self.assertEqual(output, {p: v for p, v in files.items() if not p.startswith("tailor-template/")})

    def test_codex_policy_only_for_owner_invoked_skills(self):
        output, names = generate({"example/SKILL.md": (skill(extra=b"metadata:\n  invocation: user\n"), False)})
        self.assertEqual(names, ["example"])
        self.assertEqual(output["example/agents/openai.yaml"], (OPENAI_POLICY, False))
        with self.assertRaisesRegex(ValueError, "already supplies"):
            generate({"example/SKILL.md": (skill(extra=b"metadata:\n  invocation: user\n"), False),
                      "example/agents/openai.yaml": (b"custom: true\n", False)})


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        base = Path(self.temporary.name)
        self.root = base / "mirror"
        self.source = base / "upstream"
        (self.root / ".claude-plugin").mkdir(parents=True)
        (self.root / ".claude-plugin/plugin.json").write_text('{"name":"workcharter","version":"0.0.0"}\n')
        self.add_skill("example")
        self.commit = "a" * 40

    def add_skill(self, name, extra=b""):
        folder = self.source / "template/agents/skills" / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_bytes(skill(name, extra))
        return folder

    def run_sync(self, check=False):
        return sync(self.root, self.source, None if check else "v0.4.0", self.commit, check)

    def test_idempotence_preserves_content_and_mtimes(self):
        self.run_sync()
        before = snapshot(self.root)
        mtimes = {p: p.stat().st_mtime_ns for p in self.root.rglob("*") if p.is_file()}
        self.assertFalse(self.run_sync()["changed"])
        self.assertEqual(snapshot(self.root), before)
        self.assertEqual({p: p.stat().st_mtime_ns for p in mtimes}, mtimes)
        self.assertFalse(self.run_sync(check=True)["changed"])
        record = json.loads((self.root / "mirror.json").read_bytes())
        self.assertEqual(record["tag"], "v0.4.0")
        self.assertEqual(record["commit"], self.commit)
        self.assertEqual(record["skills"], ["example"])
        self.assertEqual(record["exclude"], ["tailor-template"])
        self.assertEqual(json.loads((self.root / ".claude-plugin/plugin.json").read_bytes())["version"], "0.4.0")

    def test_removed_upstream_skill_and_stale_files_are_deleted(self):
        old = self.add_skill("removed")
        self.run_sync()
        (old / "SKILL.md").unlink()
        old.rmdir()
        (self.root / "skills/example/stale.txt").write_bytes(b"stale")
        report = self.run_sync()
        self.assertEqual(report["skills"]["removed"], ["removed"])
        self.assertEqual(report["skills"]["changed"], ["example"])
        self.assertFalse((self.root / "skills/removed").exists())
        self.assertFalse((self.root / "skills/example/stale.txt").exists())

    def test_check_reports_edits_additions_and_deletions_without_writing(self):
        folder = self.add_skill("another")
        (folder / "references").mkdir()
        (folder / "references/detail.md").write_bytes(b"detail")
        self.run_sync()
        (self.root / "skills/example/SKILL.md").write_bytes(b"hand edit")
        (self.root / "skills/another/references/detail.md").unlink()
        (self.root / "skills/example/extra.txt").write_bytes(b"extra")
        before = snapshot(self.root)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = main(["--root", str(self.root), "--source", str(self.source), "--check"])
        self.assertEqual(result, 1)
        self.assertIn("changed: skills/example/SKILL.md", output.getvalue())
        self.assertIn("added: skills/another/references/detail.md", output.getvalue())
        self.assertIn("removed: skills/example/extra.txt", output.getvalue())
        self.assertEqual(snapshot(self.root), before)

    def test_check_detects_manifest_and_plugin_version_drift(self):
        self.run_sync()
        for relative, key, value in (("mirror.json", "exclude", []), (".claude-plugin/plugin.json", "version", "9.0.0")):
            path = self.root / relative
            data = json.loads(path.read_bytes())
            data[key] = value
            path.write_text(json.dumps(data))
        report = self.run_sync(check=True)
        self.assertIn("changed: mirror.json", report["differences"])
        self.assertIn("changed: .claude-plugin/plugin.json", report["differences"])

    def test_invalid_tag_and_missing_extracted_commit_do_not_write(self):
        for tag, commit in (("--upload-pack=bad", self.commit), ("v0.4.0\n", self.commit), ("v0.4.0", None)):
            with self.subTest(tag=tag, commit=commit), self.assertRaises(ValueError):
                sync(self.root, self.source, tag, commit, False)
        self.assertFalse((self.root / "skills").exists())

    def test_symlinks_are_rejected_without_touching_target(self):
        self.run_sync()
        target = self.root.parent / "target"
        target.write_bytes(b"outside")
        (self.root / "skills/example/link").symlink_to(target)
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.run_sync()
        self.assertEqual(target.read_bytes(), b"outside")

    def test_git_checkout_uses_tag_instead_of_working_tree(self):
        def git(*args):
            return subprocess.run(["git", "-C", str(self.source), *args], check=True, capture_output=True).stdout
        git("init", "--quiet")
        (self.source / ".gitattributes").write_text(
            "template/agents/skills/example/assets/* export-ignore\n"
            "template/agents/skills/example/references/* export-subst\n"
        )
        folder = self.source / "template/agents/skills/example"
        (folder / "assets").mkdir()
        (folder / "assets/data.bin").write_bytes(b"\x00\xff")
        (folder / "references").mkdir()
        reference = b"Keep literal substitution markers: $Format:%H$\n"
        (folder / "references/detail.md").write_bytes(reference)
        git("add", ".")
        git("-c", "user.name=Test", "-c", "user.email=", "commit", "--quiet", "-m", "Fixture")
        git("tag", "v0.4.0")
        commit = git("rev-parse", "HEAD").decode().strip()
        (self.source / "template/agents/skills/example/SKILL.md").write_bytes(b"uncommitted edit")
        files, resolved = source_files(self.source, "v0.4.0", None)
        self.assertEqual(files["example/SKILL.md"], (skill(), False))
        self.assertEqual(files["example/assets/data.bin"], (b"\x00\xff", False))
        self.assertEqual(files["example/references/detail.md"], (reference, False))
        self.assertEqual(resolved, commit)
        with self.assertRaisesRegex(ValueError, "expected"):
            source_files(self.source, "v0.4.0", "b" * 40)

    def test_tag_only_fetch_ignores_same_named_branch_without_checkout(self):
        def git(directory, *args):
            return subprocess.run(["git", "-C", str(directory), *args], check=True, capture_output=True).stdout
        git(self.source, "init", "--quiet")
        git(self.source, "add", ".")
        git(self.source, "-c", "user.name=Test", "-c", "user.email=", "commit", "--quiet", "-m", "Tagged fixture")
        git(self.source, "tag", "v0.4.0")
        commit = git(self.source, "rev-parse", "HEAD").decode().strip()
        (self.source / "template/agents/skills/example/SKILL.md").write_bytes(b"Same-named branch content")
        git(self.source, "add", ".")
        git(self.source, "-c", "user.name=Test", "-c", "user.email=", "commit", "--quiet", "-m", "Branch fixture")
        git(self.source, "branch", "v0.4.0")
        fetched = self.root.parent / "tag-only"
        fetched.mkdir()
        git(fetched, "init", "--quiet")
        git(fetched, "fetch", "--depth", "1", "--no-tags", self.source.as_uri(), "refs/tags/v0.4.0:refs/tags/v0.4.0")
        self.assertEqual([path.name for path in fetched.iterdir()], [".git"])
        self.assertEqual(git(fetched, "for-each-ref", "--format=%(refname)").decode().splitlines(), ["refs/tags/v0.4.0"])
        files, resolved = source_files(fetched, "v0.4.0", None)
        self.assertEqual(files["example/SKILL.md"], (skill(), False))
        self.assertEqual(resolved, commit)


if __name__ == "__main__":
    unittest.main()
