#!/usr/bin/env python3
"""Record reviewed paths from git and reconcile them with a GitHub pull request.

Run a trusted copy, never one from the change under review, with python3 -I -B, from the reviewed clone.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from itertools import zip_longest
from pathlib import Path

# The minimum Python of the project tools' _lib module, repeated so this file runs on its own. A test ties the two numbers.
MIN_PYTHON = (3, 13)
if sys.version_info < MIN_PYTHON:
    sys.stderr.write(
        f"error: these tools need Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer; this is Python "
        f"{sys.version.split()[0]} ({sys.executable}). Run them with a newer Python, for example: "
        f"uv run --python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} python {sys.argv[0] or __file__}. "
        f"If this appeared during `copier copy`, start Copier with that Python: "
        f"uvx --python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} copier copy <template> <folder>\n")
    raise SystemExit(2)


class ReviewedFilesError(Exception):
    """The reviewed files could not be recorded or reconciled."""


def read_command(root: Path, *args: str, error: str) -> bytes:
    try:
        return subprocess.run(
            args, cwd=root, check=True, capture_output=True, timeout=120,
        ).stdout
    except (OSError, subprocess.SubprocessError) as exc:
        raise ReviewedFilesError(error) from exc


def manifest_bytes(names: list[bytes]) -> bytes:
    return b"".join(name + b"\n" for name in sorted(names))


def write_manifest(root: Path, base: str, head: str, pr: int, directory: Path | None) -> Path:
    raw = read_command(root, "git", "diff", "--name-only", "-z", f"{base}...{head}", "--",
                       error="cannot read git diff for the reviewed commits")
    names = raw.split(b"\0")[:-1]
    if any(b"\n" in name or b"\r" in name for name in names):
        raise ReviewedFilesError("a current filename holds a line break, so no manifest can list it")
    folder = Path(tempfile.mkdtemp(prefix="reviewed-files.", dir=directory))
    path = folder / f"reviewed-files-{pr}-{base}-{head}.txt"
    try:
        path.write_bytes(manifest_bytes(names))
    except OSError:
        shutil.rmtree(folder)
        raise
    return path


def changed_count(pr: object, head: str) -> int:
    if not isinstance(pr, dict) or not isinstance(pr.get("head"), dict) or pr["head"].get("sha") != head:
        raise ReviewedFilesError(f"the pull request's head is not the reviewed head {head}")
    count = pr.get("changed_files")
    if type(count) is not int or count < 0:
        raise ReviewedFilesError(f"the pull request's changed_files is {count!r}, not a count")
    return count


def live_name(item: object) -> bytes:
    if not isinstance(item, dict):
        raise ReviewedFilesError("a page of the live list holds a record that is not a file")
    name = item.get("filename")
    old = item.get("previous_filename")
    if item.get("status") in ("renamed", "copied") and not (isinstance(old, str) and old):
        raise ReviewedFilesError(f"{name!r} is {item['status']} but has no old path")
    if old is None:
        old = ""
    if not isinstance(name, str) or not name or not isinstance(old, str):
        raise ReviewedFilesError(f"the live list holds an invalid filename or old path: {item!r}")
    if any(char in name or char in old for char in "\r\n"):
        raise ReviewedFilesError(f"the live list holds a filename or old path with a line break: {item!r}")
    return name.encode("utf-8")


def live_names(text: str) -> list[bytes]:
    decoder = json.JSONDecoder()
    text = text.lstrip()
    if not text:
        raise ReviewedFilesError("no page of the live list came back")
    names = []
    while text:
        page, end = decoder.raw_decode(text)
        if not isinstance(page, list):
            raise ReviewedFilesError("a page of the live list is not a list of files")
        names.extend(live_name(item) for item in page)
        text = text[end:].lstrip()
    if len(names) >= 3000:
        raise ReviewedFilesError("3000 or more files: GitHub stops listing there, so the list cannot be complete")
    return names


def path_preview(line: bytes | None) -> str:
    if line is None:
        return "end of file"
    path = line.removesuffix(b"\n")
    preview = repr(path[:96])
    if len(path) > 96:
        preview += "..."
    if not line.endswith(b"\n"):
        preview += " (missing final LF)"
    return preview


def reconcile(root: Path, repo: str, pr: int, head: str, manifest: Path) -> None:
    endpoint = f"repos/{repo}/pulls/{pr}"
    before = read_command(root, "gh", "api", endpoint, error="cannot read the pull request before the live list")
    pages = read_command(root, "gh", "api", "--paginate", f"{endpoint}/files?per_page=100",
                         error="cannot read every page of the live list")
    after = read_command(root, "gh", "api", endpoint, error="cannot read the pull request after the live list")
    count = changed_count(json.loads(before.decode("utf-8")), head)
    if count != changed_count(json.loads(after.decode("utf-8")), head):
        raise ReviewedFilesError("the pull request's changed_files count changed while it was read")
    names = live_names(pages.decode("utf-8"))
    distinct = len(set(names))
    if distinct != count:
        raise ReviewedFilesError(f"GitHub listed {distinct} distinct files, but the pull request changes {count}")
    reviewed = manifest.read_bytes()
    live = manifest_bytes(names)
    if live != reviewed:
        pairs = zip_longest(io.BytesIO(reviewed), io.BytesIO(live))
        for number, (expected, actual) in enumerate(pairs, 1):
            if expected != actual:
                raise ReviewedFilesError(
                    f"the live list differs from the reviewed manifest at line {number} "
                    f"(reviewed {path_preview(expected)}, live {path_preview(actual)})"
                )


def commit_sha(value: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", value):
        raise argparse.ArgumentTypeError("expected a full commit SHA")
    return value


def repository(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+", value) or value.split("/")[1] in (".", ".."):
        raise argparse.ArgumentTypeError("expected a GitHub repository as owner/repo")
    return value


def pull_number(value: str) -> int:
    if not re.fullmatch(r"[1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("expected a positive pull request number")
    return int(value)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    record = commands.add_parser("manifest", help="record the reviewed paths from git")
    record.add_argument("--base", required=True, type=commit_sha)
    record.add_argument("--head", required=True, type=commit_sha)
    record.add_argument("--pr", required=True, type=pull_number)
    record.add_argument("--directory", type=Path, help="parent for the private folder, outside the checkout")
    compare = commands.add_parser("reconcile", help="compare the manifest with the live GitHub file list")
    compare.add_argument("--repo", required=True, type=repository)
    compare.add_argument("--pr", required=True, type=pull_number)
    compare.add_argument("--head", required=True, type=commit_sha)
    compare.add_argument("--manifest", required=True, type=Path)
    args = parser.parse_args()
    root = Path(os.environ.get("REPO_ROOT") or Path.cwd())
    try:
        if args.command == "manifest":
            path = write_manifest(root, args.base, args.head, args.pr, args.directory)
            print(f"manifest: {path}")
        else:
            reconcile(root, args.repo, args.pr, args.head, args.manifest)
            print("MATCH: the live list is the reviewed list")
    except (ReviewedFilesError, OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
