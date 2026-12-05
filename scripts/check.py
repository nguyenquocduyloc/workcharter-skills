#!/usr/bin/env python3
"""Run the same complete validation in PR CI and before an automated sync is pushed."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

SKILLS_VERSION = "1.10.1"
CLAUDE_VERSION = "2.1.337"
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")


def check_listing(output: str, expected: list[str]) -> None:
    """The pinned CLI has no JSON list mode. Verify both its count and displayed names."""
    plain = ANSI.sub("", output)
    counts = re.findall(r"\bFound (\d+) skills?\b", plain)
    names = re.findall(r"(?m)^\s*│ {4}([a-z0-9]+(?:-[a-z0-9]+)*)[ \t]*$", plain)
    if counts != [str(len(expected))] or sorted(names) != sorted(expected):
        raise ValueError(f"skills listing differs from mirror.json: expected {sorted(expected)}, "
                         f"found {sorted(names)} (counts: {counts})\n{plain}")


def run(command: list[str], root: Path, env: dict[str, str], capture: bool = False) -> str:
    print("+ " + " ".join(command), flush=True)
    result = subprocess.run(command, cwd=root, env=env, text=True, check=True,
                            stdout=subprocess.PIPE if capture else None)
    return result.stdout or ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="workcharter checkout containing the recorded tag")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    env = dict(os.environ, DO_NOT_TRACK="1", DISABLE_TELEMETRY="1", NO_COLOR="1")
    try:
        run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], root, env)
        run([sys.executable, "scripts/validate_skills.py"], root, env)
        run([sys.executable, "scripts/sync_skills.py", "--source", str(args.source.resolve()), "--check"], root, env)
        run(["npx", "-y", f"@anthropic-ai/claude-code@{CLAUDE_VERSION}", "plugin", "validate", "."], root, env)
        output = run(["npx", "-y", f"skills@{SKILLS_VERSION}", "add", ".", "--list"], root, env, capture=True)
        expected = json.loads((root / "mirror.json").read_bytes())["skills"]
        check_listing(output, expected)
        print(f"skills@{SKILLS_VERSION} found exactly {len(expected)} mirrored skills.")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print("All validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
