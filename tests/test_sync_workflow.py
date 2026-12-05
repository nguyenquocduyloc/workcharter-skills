"""Exercise the sync workflow's actual shell steps with Git/GitHub writes mocked."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_skills import parse_documents  # noqa: E402

STUB = r'''#!/usr/bin/env python3
import json, os
from pathlib import Path
import sys
name = Path(sys.argv[0]).name
args = sys.argv[1:]
with open(os.environ['SMOKE_LOG'], 'a') as stream:
    stream.write(json.dumps([name, *args]) + '\n')
if name == 'gh':
    if args[:2] == ['api', 'repos/nguyenquocduyloc/workcharter/releases/latest']:
        print('v0.4.0')
    elif args[:2] == ['api', 'repos/' + os.environ['GITHUB_REPOSITORY'] + '/pulls']:
        fields = dict(args[i + 1].split('=', 1) for i, arg in enumerate(args) if arg == '-f')
        assert args[args.index('-X') + 1] == 'GET'
        assert fields['state'] == 'open' and fields['base'] == 'main'
        pulls = []
        if os.environ.get('MOCK_FORK_PR'):
            pulls.append(('outside-contributor:sync/v0.4.1', os.environ['MOCK_FORK_PR']))
        if os.environ.get('MOCK_PR'):
            pulls.append((os.environ['GITHUB_REPOSITORY_OWNER'] + ':sync/v0.4.1', os.environ['MOCK_PR']))
        print(next((number for head, number in pulls if head == fields['head']), ''))
    elif args[:2] == ['pr', 'list']:
        # The old unqualified lookup also matches a fork's branch with the same name.
        print(os.environ.get('MOCK_PR') or os.environ.get('MOCK_FORK_PR', ''))
    elif args[:2] == ['pr', 'create']:
        print('mock pull request created')
    else:
        raise SystemExit('Unexpected gh command: ' + repr(args))
elif name == 'git':
    if args[:1] == ['write-tree']:
        print('a' * 40)
    elif args[:1] == ['ls-remote'] and os.environ.get('MOCK_BRANCH'):
        print('b' * 40 + '\trefs/heads/sync/v0.4.1')
    elif args[:1] == ['rev-parse']:
        print(('c' if os.environ.get('MOCK_MISMATCH') else 'a') * 40)
'''


class SyncWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / ".github/workflows/sync.yml"
        result = parse_documents([{"path": str(path), "yaml": path.read_text()}])[0]
        if "error" in result:
            raise ValueError(result["error"])
        cls.steps = result["data"]["jobs"]["sync"]["steps"]
        cls.select = next(step["run"] for step in cls.steps if step.get("id") == "release")
        cls.publish_name = "Push the validated branch and open a pull request"
        cls.publish = next(step["run"] for step in cls.steps if step.get("name") == cls.publish_name)

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="workflow-smoke-", dir=ROOT / ".scratch")
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.binaries = self.base / "bin"
        self.binaries.mkdir()
        for name in ("gh", "git"):
            path = self.binaries / name
            path.write_text(STUB)
            path.chmod(0o755)

    def run_step(self, script, **variables):
        work = self.base / str(len(list(self.base.iterdir())))
        work.mkdir()
        (work / ".scratch").mkdir()
        (work / "mirror.json").write_text(json.dumps({"tag": "v0.4.0"}))
        (work / ".scratch/sync-report.json").write_text(json.dumps({
            "tag": "v0.4.1", "commit": "d" * 40,
            "skills": {"added": ["new-skill"], "removed": ["old-skill"], "changed": ["write-doc"]},
        }))
        log = work / "calls.jsonl"
        output = work / "output"
        env = dict(os.environ, PATH=str(self.binaries) + os.pathsep + os.environ["PATH"],
                   GITHUB_REPOSITORY="nguyenquocduyloc/workcharter-skills",
                   GITHUB_REPOSITORY_OWNER="nguyenquocduyloc",
                   GITHUB_OUTPUT=str(output), SMOKE_LOG=str(log),
                   SOURCE_TAG="v0.4.1", SYNC_BRANCH="sync/v0.4.1", **variables)
        result = subprocess.run(["bash", "-euo", "pipefail", "-c", script], cwd=work, env=env,
                                text=True, capture_output=True)
        calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
        values = dict(line.split("=", 1) for line in output.read_text().splitlines()) if output.exists() else {}
        return result, calls, values, work

    def test_recorded_and_latest_release_are_noops(self):
        for tag in ("", "v0.4.0"):
            with self.subTest(tag=tag):
                result, calls, values, work = self.run_step(self.select, INPUT_TAG=tag)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(values, {"needed": "false"})

    def test_invalid_tags_are_rejected_before_github_calls(self):
        for tag in ("v0.4.1;bad", "v0.4", "v0.4.1\n", "$(touch marker)"):
            with self.subTest(tag=tag):
                result, calls, values, work = self.run_step(self.select, INPUT_TAG=tag)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(calls, [])
                self.assertEqual(values, {})
                self.assertFalse((work / "marker").exists())

    def test_new_release_selects_sync_branch(self):
        result, calls, values, work = self.run_step(self.select, INPUT_TAG="v0.4.1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(values, {"tag": "v0.4.1", "branch": "sync/v0.4.1", "needed": "true"})

    def test_existing_same_repository_pr_suppresses_sync(self):
        result, calls, values, work = self.run_step(self.select, INPUT_TAG="v0.4.1", MOCK_PR="42", MOCK_FORK_PR="77")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(values, {"needed": "false"})

    def test_fork_pr_with_same_branch_does_not_suppress_sync(self):
        result, calls, values, work = self.run_step(self.select, INPUT_TAG="v0.4.1", MOCK_FORK_PR="77")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(values, {"tag": "v0.4.1", "branch": "sync/v0.4.1", "needed": "true"})

    def test_fork_pr_with_same_branch_does_not_suppress_publication(self):
        result, calls, values, work = self.run_step(self.publish, MOCK_FORK_PR="77")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(any(call[0] == "git" and "push" in call for call in calls))
        self.assertTrue(any(call[:3] == ["gh", "pr", "create"] for call in calls))
        body = (work / ".scratch/sync-pr.md").read_text()
        for text in ("v0.4.1", "d" * 40, "Added skills: `new-skill`", "Removed skills: `old-skill`",
                     "Changed skills: `write-doc`", "write access", "Actions tab", "`validate`"):
            self.assertIn(text, body)

    def test_retry_reuses_identical_branch_and_refuses_differing_branch(self):
        result, calls, values, work = self.run_step(self.publish, MOCK_BRANCH="1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(any("push" in call for call in calls))
        self.assertTrue(any(call[:3] == ["gh", "pr", "create"] for call in calls))
        result, calls, values, work = self.run_step(self.publish, MOCK_BRANCH="1", MOCK_MISMATCH="1")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(any("push" in call or call[:3] == ["gh", "pr", "create"] for call in calls))

    def test_publication_does_not_duplicate_same_repository_pr(self):
        result, calls, values, work = self.run_step(self.publish, MOCK_PR="42", MOCK_FORK_PR="77")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(any(call[:3] == ["gh", "pr", "create"] for call in calls))

    def test_validation_precedes_publication_without_ci_dispatch(self):
        validate = next(i for i, step in enumerate(self.steps) if
                        step.get("name") == "Validate the regenerated tree before any push or pull request")
        publish = next(i for i, step in enumerate(self.steps) if step.get("name") == self.publish_name)
        self.assertLess(validate, publish)
        self.assertNotIn("gh workflow run", self.publish)


if __name__ == "__main__":
    unittest.main()
