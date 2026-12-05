#!/usr/bin/env python3
"""Generate the mirror from a workcharter release; --check detects drift without writing."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from _frontmatter import NAME, front_matter, metadata

SOURCE_REPOSITORY = "https://github.com/nguyenquocduyloc/workcharter"
SOURCE_PATH = "template/agents/skills"
EXCLUDE = ("tailor-template",)
TAG = re.compile(r"v[0-9]+\.[0-9]+\.[0-9]+")
COMMIT = re.compile(r"[0-9a-f]{40}")
COMPATIBILITY = (
    "Requires a project generated from workcharter, including its work/ tracker, tools/ and agents/ files. "
    "See https://github.com/nguyenquocduyloc/workcharter."
)
OPENAI_POLICY = b"policy:\n  allow_implicit_invocation: false\n"
# File content plus the executable bit, the permission information Git preserves.
Files = dict[str, tuple[bytes, bool]]


def git(source: Path, *args: str) -> bytes:
    result = subprocess.run(["git", "-C", str(source), *args], capture_output=True, check=False)
    if result.returncode:
        raise ValueError(result.stderr.decode("utf-8", errors="replace").strip())
    return result.stdout


def snapshot(directory: Path) -> Files:
    """Read a tree without following links. A link is drift, never an input to generation."""
    if directory.is_symlink():
        raise ValueError(f"refusing symlink directory: {directory}")
    files: Files = {}
    if not directory.exists():
        return files
    if not directory.is_dir():
        raise ValueError(f"not a directory: {directory}")
    for current, dirs, names in os.walk(directory, followlinks=False):
        base = Path(current)
        for name in list(dirs):
            if (base / name).is_symlink():
                names.append(name)
                dirs.remove(name)
        for name in names:
            path = base / name
            if path.is_symlink():
                raise ValueError(f"refusing symlink: {path}")
            files[path.relative_to(directory).as_posix()] = (path.read_bytes(), bool(path.stat().st_mode & 0o111))
    return files


def source_files(source: Path, tag: str, commit: str | None) -> tuple[Files, str]:
    if not TAG.fullmatch(tag):
        raise ValueError("tag must match ^v[0-9]+\\.[0-9]+\\.[0-9]+$")
    if (source / ".git").exists():
        resolved = git(source, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}").decode().strip()
        if commit is not None and commit != resolved:
            raise ValueError(f"tag {tag} resolves to {resolved}, expected {commit}")
        files: Files = {}
        # Read blobs directly: git archive can apply export-ignore/export-subst attributes.
        for entry in git(source, "ls-tree", "-rz", resolved, "--", SOURCE_PATH).split(b"\0"):
            if not entry:
                continue
            header, raw_path = entry.split(b"\t", 1)
            mode, kind, oid = header.split()
            path = Path(raw_path.decode("utf-8"))
            if kind != b"blob" or mode not in (b"100644", b"100755") or path.is_absolute() or ".." in path.parts:
                raise ValueError(f"unsupported upstream tree entry: {path}")
            relative = path.relative_to(SOURCE_PATH).as_posix()
            files[relative] = (git(source, "cat-file", "blob", oid.decode("ascii")), mode == b"100755")
        return files, resolved
    if commit is None or not COMMIT.fullmatch(commit):
        raise ValueError("an extracted tree requires --commit with the tag's full commit SHA")
    directory = source / SOURCE_PATH
    if not directory.is_dir():
        raise ValueError(f"missing upstream skills directory: {directory}")
    return snapshot(directory), commit


def transform(data: bytes) -> tuple[bytes, bool]:
    meta = metadata(data)
    owner_only = meta.get("invocation") == "user"
    additions: list[bytes] = []
    match = front_matter(data)
    keys = set(re.findall(rb"^([^\s:]+):", match.group(1), re.M))
    if owner_only:
        if b"disable-model-invocation" in keys:
            raise ValueError("upstream already declares disable-model-invocation; review the transform")
        additions.append(b"disable-model-invocation: true")
    if meta.get("requires") == "work-tracker":
        if b"compatibility" in keys:
            raise ValueError("upstream already declares compatibility; review the transform")
        additions.append(b"compatibility: " + COMPATIBILITY.encode("utf-8"))
    newline = b"\r\n" if data[:match.start(1)].endswith(b"\r\n") else b"\n"
    insertion = b"".join(line + newline for line in additions)
    return data[:match.start(2)] + insertion + data[match.start(2):], owner_only


def generate(files: Files) -> tuple[Files, list[str]]:
    names = sorted({path.split("/")[0] for path in files})
    if not names:
        raise ValueError("upstream contains no skills")
    output: Files = {}
    included: list[str] = []
    for name in names:
        if name in EXCLUDE:
            continue
        if not NAME.fullmatch(name) or len(name) > 64 or f"{name}/SKILL.md" not in files:
            raise ValueError(f"invalid upstream skill folder or missing SKILL.md: {name}")
        included.append(name)
        for path, value in files.items():
            if path.startswith(name + "/"):
                output[path] = value
        data, executable = output[f"{name}/SKILL.md"]
        converted, owner_only = transform(data)
        output[f"{name}/SKILL.md"] = converted, executable
        if owner_only:
            policy = f"{name}/agents/openai.yaml"
            if policy in output:
                raise ValueError(f"upstream already supplies {policy}; review the transform")
            output[policy] = OPENAI_POLICY, False
    if not included:
        raise ValueError("the exclude list leaves no skills to mirror")
    return output, included


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def changed_skills(before: Files, after: Files) -> dict[str, list[str]]:
    old = {path.split("/")[0] for path in before}
    new = {path.split("/")[0] for path in after}
    changed = [name for name in sorted(old & new) if
               {p: v for p, v in before.items() if p.startswith(name + "/")} !=
               {p: v for p, v in after.items() if p.startswith(name + "/")}]
    return {"added": sorted(new - old), "removed": sorted(old - new), "changed": changed}


def replace_skills(root: Path, files: Files) -> None:
    """Stage a complete tree and restore the previous tree if replacement fails."""
    destination = root / "skills"
    with tempfile.TemporaryDirectory(prefix=".sync-", dir=root) as temporary:
        stage = Path(temporary) / "skills"
        stage.mkdir()
        for relative, (data, executable) in files.items():
            path = stage / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            path.chmod(0o755 if executable else 0o644)
        previous = Path(temporary) / "previous"
        if destination.exists():
            destination.rename(previous)
        try:
            stage.rename(destination)
        except OSError:
            if previous.exists():
                previous.rename(destination)
            raise


def sync(root: Path, source: Path, tag: str | None, commit: str | None, check: bool) -> dict:
    record_path = root / "mirror.json"
    record = json.loads(record_path.read_bytes()) if record_path.exists() else None
    if check:
        if not isinstance(record, dict):
            raise ValueError("--check requires mirror.json")
        if tag is not None and tag != record["tag"]:
            raise ValueError("--check must use the tag recorded in mirror.json")
        tag = record["tag"]
        commit = record["commit"] if commit is None else commit
    if tag is None:
        raise ValueError("generation requires --tag")
    inputs, resolved = source_files(source, tag, commit)
    expected, names = generate(inputs)
    before = snapshot(root / "skills")
    manifest = {
        "source_repository": SOURCE_REPOSITORY,
        "tag": tag,
        "commit": resolved,
        "exclude": list(EXCLUDE),
        "skills": names,
    }
    plugin_path = root / ".claude-plugin" / "plugin.json"
    if plugin_path.is_symlink() or record_path.is_symlink():
        raise ValueError("generated manifests must not be symlinks")
    plugin = json.loads(plugin_path.read_bytes())
    plugin["version"] = tag[1:]
    generated = {"mirror.json": json_bytes(manifest), ".claude-plugin/plugin.json": json_bytes(plugin)}
    differences = []
    for path in sorted(before.keys() | expected.keys()):
        if before.get(path) != expected.get(path):
            action = "added" if path not in before else "removed" if path not in expected else "changed"
            differences.append(f"{action}: skills/{path}")
    for path, data in generated.items():
        if not (root / path).is_file() or (root / path).read_bytes() != data:
            differences.append(f"changed: {path}")
    report = {"tag": tag, "commit": resolved, "changed": bool(differences),
              "skills": changed_skills(before, expected), "differences": differences}
    if not check:
        if before != expected:
            replace_skills(root, expected)
        for path, data in generated.items():
            if not (root / path).exists() or (root / path).read_bytes() != data:
                (root / path).write_bytes(data)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="workcharter checkout or extracted repository tree")
    parser.add_argument("--tag", help="release tag (defaults to mirror.json in check mode)")
    parser.add_argument("--commit", help="required for extracted trees; verified against Git tags for checkouts")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="destination repository")
    parser.add_argument("--check", action="store_true", help="report drift from the recorded tag without writing")
    parser.add_argument("--report", type=Path, help="write a JSON change report (generation only)")
    args = parser.parse_args(argv)
    try:
        if args.check and args.report:
            raise ValueError("--report is for generation only; --check writes nothing")
        report = sync(args.root.resolve(), args.source.resolve(), args.tag, args.commit, args.check)
        if args.report:
            args.report.write_bytes(json_bytes(report))
    except (OSError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if report["differences"]:
        print("Mirror drift:" if args.check else f"Mirrored {report['tag']} ({report['commit']}):")
        print("\n".join(report["differences"]))
    else:
        print(f"Mirror is up to date ({report['tag']}).")
    return 1 if args.check and report["changed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
