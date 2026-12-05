"""Locate front matter without changing its bytes; read workcharter's metadata subset."""
from __future__ import annotations

import json
import re

FRONT_MATTER = re.compile(rb"\A---[ \t]*\r?\n(.*?)^(---[ \t]*(?:\r?\n|\Z))", re.M | re.S)
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def front_matter(data: bytes) -> re.Match[bytes]:
    match = FRONT_MATTER.match(data)
    if match is None:
        raise ValueError("SKILL.md must start with YAML front matter delimited by ---")
    return match


def metadata(data: bytes) -> dict[str, str]:
    """Read the upstream block string map, failing on unsupported syntax instead of losing policy.

    This is deliberately not a YAML parser. Full YAML validation is a separate check.
    workcharter writes one-level, indented metadata with plain or quoted string values.
    """
    lines = front_matter(data).group(1).decode("utf-8").splitlines()
    result: dict[str, str] = {}
    active = False
    seen = False
    seen_key = False
    for line in lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith((" ", "\t")):
            if not re.match(r"[a-z][a-z0-9-]*:(?:[ \t]|$)", line):
                raise ValueError("generation requires unquoted, unindented top-level keys")
            seen_key = True
            active = bool(re.fullmatch(r"metadata:[ \t]*(?:#.*)?", line))
            if line.startswith("metadata:"):
                if seen or not active:
                    raise ValueError("metadata must be a single indented string map")
                seen = True
            continue
        if not seen_key:
            raise ValueError("generation requires unquoted, unindented top-level keys")
        if not active:
            continue
        entry = re.fullmatch(r" +([A-Za-z0-9_/-]+):[ \t]*(.*)", line)
        if entry is None:
            raise ValueError(f"unsupported metadata entry: {line!r}")
        key, scalar = entry.groups()
        value_match = re.fullmatch(r'''("(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[^\s\[\]{}&*!|>'"#]+)[ \t]*(?:#.*)?''', scalar)
        if value_match is None or key in result:
            raise ValueError(f"metadata.{key} must be a unique, single-line string")
        value = value_match.group(1)
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'"):
            value = value[1:-1].replace("''", "'")
        elif value.lower() in {"true", "false", "null", "~"} or re.fullmatch(r"[-+]?\d+(?:\.\d+)?", value):
            raise ValueError(f"metadata.{key} must be a string")
        result[key] = value
    return result
