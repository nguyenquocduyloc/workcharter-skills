from __future__ import annotations

import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_skills import OPENAI_POLICY, main, parse_documents, validate, validate_fields  # noqa: E402


class FieldTests(unittest.TestCase):
    def test_all_supported_fields_and_boundary_lengths(self):
        name = "x" * 64
        fields = {"name": name, "description": "d" * 1024, "compatibility": "c" * 500,
                  "license": "MIT", "metadata": {"invocation": "user", "version": "1"},
                  "allowed-tools": "Read Bash(git:*)", "disable-model-invocation": True}
        self.assertEqual(validate_fields(fields, name), [])

    def test_invalid_fields(self):
        cases = [
            ("name", "Upper"), ("name", "a--b"), ("name", "-a"), ("name", "a-"),
            ("name", "a_b"), ("name", "a" * 65), ("name", "a\n"), ("name", "é"),
            ("description", ""), ("description", " "), ("description", "d" * 1025), ("description", 5),
            ("compatibility", "c" * 501), ("compatibility", ""), ("compatibility", []),
            ("metadata", {"invocation": True}), ("metadata", {"nested": {"key": "value"}}),
            ("metadata", []), ("metadata", None), ("unknown-field", "value"),
            ("allowed-tools", ["Read"]), ("allowed-tools", "Read\nWrite"), ("license", 5),
            ("disable-model-invocation", "true"),
        ]
        for key, value in cases:
            with self.subTest(key=key, value=value):
                fields = {"name": "example", "description": "Do useful work.", key: value}
                self.assertTrue(validate_fields(fields, str(fields["name"])))

    def test_missing_name_description_folder_mismatch_and_nonmapping(self):
        for data in ({}, {"name": "example"}, {"description": "Description"}, [], None, "text"):
            with self.subTest(data=data):
                self.assertTrue(validate_fields(data, "example"))
        self.assertTrue(validate_fields({"name": "another", "description": "Description"}, "example"))

    def test_policy_markers_require_their_generated_fields(self):
        for metadata in ({"invocation": "user"}, {"requires": "work-tracker"}):
            with self.subTest(metadata=metadata):
                self.assertTrue(validate_fields({"name": "example", "description": "Description", "metadata": metadata}, "example"))


class YAMLTests(unittest.TestCase):
    def test_real_yaml_parser_handles_folded_and_quoted_scalars(self):
        result = parse_documents([{"path": "example/SKILL.md", "yaml":
            'name: example\ndescription: >-\n  Do useful\n  work.\nmetadata:\n  version: "1"\n'}])[0]
        self.assertEqual(result["data"]["description"], "Do useful work.")
        self.assertEqual(validate_fields(result["data"], "example"), [])

    def test_invalid_yaml_duplicate_keys_tags_and_nonstring_keys_fail(self):
        for yaml in ("name: [unterminated", "name: one\nname: two\n", "metadata: {version: one, version: two}",
                     "name: !custom example", "metadata: {1: value}"):
            with self.subTest(yaml=yaml):
                result = parse_documents([{"path": "example/SKILL.md", "yaml": yaml}])[0]
                self.assertIn("error", result)

    def test_validator_cli_negative_case(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            folder = root / "skills/example"
            folder.mkdir(parents=True)
            path = folder / "SKILL.md"
            path.write_text("---\nname: example\ndescription: Valid description.\n---\nBody\n")
            self.assertEqual(validate(root), (1, []))
            path.write_text("---\nname: example\ndescription: [invalid\n---\nBody\n")
            error = io.StringIO()
            with contextlib.redirect_stderr(error):
                self.assertEqual(main(["--root", str(root)]), 1)
            self.assertIn("skills/example/SKILL.md", error.getvalue())

    def test_owner_only_skill_requires_exact_codex_policy(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            folder = root / "skills/example"
            folder.mkdir(parents=True)
            (folder / "SKILL.md").write_text(
                "---\nname: example\ndescription: Description\nmetadata:\n  invocation: user\n"
                "disable-model-invocation: true\n---\nBody\n"
            )
            self.assertIn("agents/openai.yaml", "\n".join(validate(root)[1]))
            (folder / "agents").mkdir()
            policy = folder / "agents/openai.yaml"
            policy.write_bytes(b"policy:\n  allow_implicit_invocation: true\n")
            self.assertTrue(validate(root)[1])
            policy.write_bytes(OPENAI_POLICY)
            self.assertEqual(validate(root), (1, []))

    def test_missing_front_matter_empty_tree_and_missing_skill_file_fail(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "skills/example").mkdir(parents=True)
            self.assertTrue(validate(root)[1])
            (root / "skills/example/SKILL.md").write_text("No front matter\n")
            self.assertTrue(validate(root)[1])


if __name__ == "__main__":
    unittest.main()
