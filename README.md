# workcharter-skills

The agent workflow of [workcharter](https://github.com/nguyenquocduyloc/workcharter), distributed as a bundle of [Agent Skills](https://agentskills.io). Install it with the skills CLI or as a Claude Code plugin.

**workcharter is the source of truth.** Everything under `skills/` is generated from a workcharter release tag and is never edited by hand. The first mirror is **v0.4.0**; [mirror.json](mirror.json) records the source commit, excluded skills and complete bundle. The plugin version is the source tag without its `v` prefix.

## What is included

| Skill | Purpose | Only you start it |
| --- | --- | --- |
| `advisor-associate` | Everyday work in any field: finds out what you want, recommends, then writes a brief or does the work. | Yes |
| `advisor-partner` | Large, uncertain or costly decisions: compares the ways, recommends one, then writes a brief or has the work done. | Yes |
| `grant-authority` | Finish agreed work while you are away, after asking what it needs from you. | Yes |
| `progress-report` | Check the evidence for each task of a plan and report how much is done. Changes nothing. | Yes |
| `second-opinion` | Get another model's view on a choice, or give one. | — |
| `orchestrate-work` | Run work that needs several agents, with an independent check. | — |
| `plan-work` | Write work down so that another session can go on with it. | — |
| `merge-work` | Take a finished change through its check and into the default branch, or undo a merge. | — |
| `review-work` | Check somebody else's change in a fresh session. | — |
| `review-security` | Look for security and privacy faults in a change. | — |
| `research-question` | Answer a question with sources, confidence and gaps. | — |
| `record-decision` | Record a decision with its options, outcome and consequences. | — |
| `model-domain` | Sharpen the terms that a project uses. | — |
| `write-doc` | Write or update a documentation page. | — |
| `write-skill` | Create or revise a skill. | — |

The skills do not need a workcharter project. In one, they also follow its limits and use its tools and work list; without it, they skip those parts. Some skills refer to each other, so install the whole bundle when you use `advisor-partner` or `orchestrate-work`. [Which one to take](https://github.com/nguyenquocduyloc/workcharter#readme) is explained in the source repository.

The skills that only you start receive `disable-model-invocation: true` for Claude Code and `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex. Other hosts may interpret these controls differently. In the Claude plugin, for example, use `/workcharter:advisor-partner`.

`tailor-template` is excluded because it only points to a guide in a generated workcharter project. New upstream skills are included automatically in a reviewed sync PR unless added to the generator's exclude list.

## Install with the skills CLI

Requires Git and Node.js 22.20 or newer. The commands below were checked with `skills@1.10.1`.

```bash
# Choose skills and target agents interactively.
npx skills add nguyenquocduyloc/workcharter-skills

# Select the whole bundle.
npx skills add nguyenquocduyloc/workcharter-skills --skill '*'

# Select one skill.
npx skills add nguyenquocduyloc/workcharter-skills --skill write-doc

# Install the whole bundle globally, across projects.
npx skills add nguyenquocduyloc/workcharter-skills --skill '*' -g

# Pin the bundle to a published distribution tag.
npx skills add nguyenquocduyloc/workcharter-skills@v0.4.0 --skill '*'
```

Project installation is the default. Add `--agent claude-code` or another supported agent to select a host. For a noninteractive Claude Code installation that copies files:

```bash
npx skills add nguyenquocduyloc/workcharter-skills --skill '*' --agent claude-code --copy -y
```

Update this bundle in the current project, discovering newly added skills and pruning unchanged skills removed upstream:

```bash
npx skills update -p -y --source nguyenquocduyloc/workcharter-skills --discover --prune
```

For a global installation:

```bash
npx skills update -g -y --source nguyenquocduyloc/workcharter-skills --discover
```

An installation pinned to a tag stays on that tag. To change its release, run `skills add` again with the desired tag or omit the tag to follow the repository.

## Install as a Claude Code plugin

In Claude Code:

```text
/plugin marketplace add nguyenquocduyloc/workcharter-skills
/plugin install workcharter@workcharter
```

The plugin exposes namespaced skills such as `/workcharter:write-doc` and `/workcharter:advisor-partner`.

**Use one installation channel in Claude Code. Installing both this plugin and the skills CLI copy creates duplicate skills.**

Refresh the marketplace in Claude Code:

```text
/plugin marketplace update workcharter
```

Or update the installed plugin from a shell, then restart Claude Code:

```bash
claude plugin update workcharter@workcharter
```

## Get the full workflow

The full workflow, including protocols, roles, tools and tracker, comes from the [workcharter Copier template](https://github.com/nguyenquocduyloc/workcharter#quick-start). With Python 3.13+, Git and Copier 9.6+ installed:

```bash
copier copy --trust gh:nguyenquocduyloc/workcharter ./my-project
```

`--trust` allows the template's generation tasks to run. Follow workcharter's quick start and bootstrap guide for project setup. This skills distribution contains only the skill folders and their supporting files.

## Contribute and maintain

Change skill text in [workcharter](https://github.com/nguyenquocduyloc/workcharter), then release it there. Do not edit `skills/` here. Changes to the generator, validation, manifests or distribution docs belong in this repository. Use one topic per PR, work on a branch, and merge with a merge commit after CI passes.

The sync workflow checks the latest stable GitHub release daily at 05:23 UTC, or accepts an optional `vMAJOR.MINOR.PATCH` tag through **Actions → Sync workcharter release → Run workflow**. It stops when the tag is already mirrored or a PR for `sync/<tag>` is already open. Before pushing or opening a PR, it regenerates the tree and runs the same complete validation as PR CI.

**On automated sync PRs, a user with write access must approve the `validate` workflow run in the Actions tab before merge.** PRs opened with `GITHUB_TOKEN` need that approval for PR CI to run. A manual `workflow_dispatch` run does not replace the required PR check. See GitHub's [workflow triggering rules](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow#triggering-a-workflow-from-a-workflow) and [required-check restrictions](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/troubleshooting-required-status-checks#checks-from-some-workflow-jobs-are-not-evaluated).

The owner must enable **Allow GitHub Actions to create and approve pull requests** in Actions settings, and protect `main` with a ruleset requiring the `validate` check. The bot only opens PRs; it does not approve or merge them. No extra secret is needed. After merging a release's sync PR, the owner publishes the matching distribution tag (for example, `v0.4.0`) so pinned installs can resolve it.

For local maintenance, use Python 3.11+, Node.js 22.20+ and Git. The Python scripts import only the standard library. Validation invokes the single pinned YAML parser, Node's `yaml@2.8.2`; CLI smoke checks pin `skills@1.10.1` and Claude Code `2.1.337`.

```bash
npm install --prefix .scratch/validation --no-save --no-package-lock --ignore-scripts yaml@2.8.2
git clone --depth 1 --branch v0.4.0 https://github.com/nguyenquocduyloc/workcharter.git .scratch/workcharter
python3 scripts/sync_skills.py --source .scratch/workcharter --tag v0.4.0
python3 scripts/check.py --source .scratch/workcharter
```

For a later mirror, substitute the tag recorded in `mirror.json`. An existing workcharter checkout also works: the generator reads the tag's Git objects and ignores working-tree edits. An extracted repository tree needs `--commit` with the tag's full commit SHA; the caller supplies that provenance.

Individual checks:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_skills.py
python3 scripts/sync_skills.py --source .scratch/workcharter --check
npx -y @anthropic-ai/claude-code@2.1.337 plugin validate .
DO_NOT_TRACK=1 DISABLE_TELEMETRY=1 npx -y skills@1.10.1 add . --list
```

Check mode writes nothing and exits nonzero with a file-by-file summary on drift. Generation copies every upstream file, preserves executable bits and replaces the generated tree to remove obsolete files. The only additions are the invocation guards and a `compatibility` line for skills declaring `metadata.requires: work-tracker`. Existing YAML is not reserialized. If upstream starts providing a field or policy file that conflicts with an addition, sync fails for review.

The generator recognizes workcharter's current plain top-level keys and indented metadata string map. Unsupported metadata syntax fails for review; the separate validator parses full YAML and verifies both invocation guards.

Claude plugin validation reports that the root `CLAUDE.md` is not loaded as plugin context. That file is for maintaining this repository; it contains only `@AGENTS.md`. Validation uses the normal mode so this expected warning does not fail CI. The separate plugin-directory checks also suggest an optional catalog icon.

## License and credits

[MIT](LICENSE), by Nguyễn Quốc Duy Lộc. The skills come from workcharter; its [ACKNOWLEDGEMENTS.md](https://github.com/nguyenquocduyloc/workcharter/blob/v0.4.0/ACKNOWLEDGEMENTS.md) credits the people, models and agent harnesses that built the workflow.
