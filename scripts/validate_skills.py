#!/usr/bin/env python3
"""Strict Agent Skills front-matter validation, allowing Claude's invocation guard.

Python imports only the standard library. YAML parsing uses Node's yaml@2.8.2,
installed with: npm install --prefix .scratch/validation --no-save --no-package-lock --ignore-scripts yaml@2.8.2
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

from _frontmatter import NAME, front_matter
from sync_skills import OPENAI_POLICY

YAML_VERSION = "2.8.2"
DEFAULT_MODULE = Path(__file__).resolve().parents[1] / ".scratch/validation/node_modules/yaml"
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools", "disable-model-invocation"}
PARSE_YAML = r"""
const fs = require('node:fs');
const path = require('node:path');
const modulePath = process.argv[1];
const version = require(path.join(modulePath, 'package.json')).version;
if (version !== process.argv[2]) throw Error(`Expected yaml@${process.argv[2]}, found ${version}`);
const YAML = require(modulePath);
function checkKeys(node) {
  if (YAML.isMap(node)) {
    for (const pair of node.items) {
      if (!YAML.isScalar(pair.key) || typeof pair.key.value !== 'string')
        throw Error('Mapping keys must be strings');
      checkKeys(pair.value);
    }
  } else if (YAML.isSeq(node)) {
    for (const item of node.items) checkKeys(item);
  }
}
const results = JSON.parse(fs.readFileSync(0, 'utf8')).map(input => {
  try {
    const doc = YAML.parseDocument(input.yaml, { version: '1.2', uniqueKeys: true });
    if (doc.errors.length || doc.warnings.length) throw Error([...doc.errors, ...doc.warnings].join('\n'));
    checkKeys(doc.contents);
    return { path: input.path, data: doc.toJS({ maxAliasCount: 100 }) };
  } catch (error) {
    return { path: input.path, error: error.message };
  }
});
process.stdout.write(JSON.stringify(results));
"""


def parse_documents(documents: list[dict], module: Path = DEFAULT_MODULE) -> list[dict]:
    result = subprocess.run(
        ["node", "-e", PARSE_YAML, str(module.resolve()), YAML_VERSION],
        input=json.dumps(documents), text=True, capture_output=True, check=False,
    )
    if result.returncode:
        raise ValueError(f"YAML parser failed; install yaml@{YAML_VERSION} as documented.\n{result.stderr.strip()}")
    return json.loads(result.stdout)


def validate_fields(data: object, folder: str) -> list[str]:
    if not isinstance(data, dict):
        return ["front matter must be a YAML mapping"]
    problems = []
    extra = data.keys() - ALLOWED_KEYS
    if extra:
        problems.append("unexpected top-level keys: " + ", ".join(sorted(extra)))
    name = data.get("name")
    if not isinstance(name, str) or not 1 <= len(name) <= 64 or not NAME.fullmatch(name):
        problems.append("name must be 1-64 lowercase letters/digits separated by single hyphens")
    if name != folder:
        problems.append(f"name must equal folder {folder!r}")
    for key, limit in (("description", 1024), ("compatibility", 500)):
        if key == "compatibility" and key not in data:
            continue
        value = data.get(key)
        if not isinstance(value, str) or not value.strip() or not 1 <= len(value) <= limit:
            problems.append(f"{key} must be a non-empty string of at most {limit} characters")
    for key in ("license", "allowed-tools"):
        if key in data and (not isinstance(data[key], str) or not data[key].strip()):
            problems.append(f"{key} must be a non-empty string")
    if isinstance(data.get("allowed-tools"), str) and any(c in data["allowed-tools"] for c in "\r\n"):
        problems.append("allowed-tools must be a space-separated, single-line string")
    if "metadata" in data:
        meta = data["metadata"]
        if not isinstance(meta, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in meta.items()):
            problems.append("metadata must be a map of strings to strings")
        elif meta.get("invocation") == "user" and data.get("disable-model-invocation") is not True:
            problems.append("metadata.invocation: user requires disable-model-invocation: true")
        if isinstance(meta, dict) and meta.get("requires") == "work-tracker" and "compatibility" not in data:
            problems.append("metadata.requires: work-tracker requires compatibility")
    if "disable-model-invocation" in data and type(data["disable-model-invocation"]) is not bool:
        problems.append("disable-model-invocation must be a boolean")
    return problems


def validate(root: Path, module: Path = DEFAULT_MODULE) -> tuple[int, list[str]]:
    skills = root / "skills"
    if skills.is_symlink() or not skills.is_dir():
        return 0, ["skills/ must be a directory, not a symlink"]
    documents = []
    errors = []
    for folder in sorted(skills.iterdir()):
        path = folder / "SKILL.md"
        relative = path.relative_to(root).as_posix()
        if folder.is_symlink() or not folder.is_dir() or path.is_symlink() or not path.is_file():
            errors.append(f"{relative}: each skill must be a directory containing a regular SKILL.md")
            continue
        try:
            block = front_matter(path.read_bytes()).group(1).decode("utf-8")
            documents.append({"path": relative, "yaml": block})
        except (OSError, ValueError) as exc:
            errors.append(f"{relative}: {exc}")
    if not documents:
        errors.append("no skills found")
        return 0, errors
    for result in parse_documents(documents, module):
        path = result["path"]
        problems = [result["error"]] if "error" in result else validate_fields(result["data"], Path(path).parent.name)
        data = result.get("data")
        if isinstance(data, dict) and isinstance(data.get("metadata"), dict) and data["metadata"].get("invocation") == "user":
            policy = (root / path).parent / "agents/openai.yaml"
            if policy.is_symlink() or not policy.is_file() or policy.read_bytes() != OPENAI_POLICY:
                problems.append("metadata.invocation: user requires the generated agents/openai.yaml policy")
        errors.extend(f"{path}: {problem}" for problem in problems)
    return len(documents), errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--yaml-module", type=Path, default=DEFAULT_MODULE)
    args = parser.parse_args(argv)
    try:
        count, errors = validate(args.root, args.yaml_module)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {count} skills with yaml@{YAML_VERSION}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
