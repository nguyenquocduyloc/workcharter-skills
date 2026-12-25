# The tier by hand

Read this when no trusted copy of the review-tier tool runs, or to see its options, what it counts, or who runs it and when. By hand, treat doubt as Tier 2.

## What it computes

- Changed lines: added plus deleted, from `git diff --numstat <base>...HEAD`. A binary file shows `-` in numstat. The local tier tool treats any binary file as Tier 2. The merge guards use GitHub's file records, which supply no binary line count, so their computed floor can be lower. Apply the local Tier 2 floor even when a guard computes Tier 0 or Tier 1.
- File list: `git diff --name-status <base>...HEAD`. Markdown means every changed file ends in `.md`. A renamed or copied file is judged by its old path too, so renaming `x.py` to `x.md` is not Markdown-only.
- Deletions: a deleted file. Every rename is Tier 2 because it counts as a deletion plus an addition, with or without edits.
- Sensitive paths: the lines of the sensitive-path list; both the old and the new path of a rename are matched. One pattern per line; blank lines and `#` comments are ignored. A name ending in a slash is a directory prefix and a name without `*` is an exact path. `*` matches within one path segment, `**` crosses directories, and a pattern with `*` that ends in a slash is a prefix as well. Other regex characters are literal. The shipped default list covers agent instructions and the harness, CI, the project's tools, `justfile` (optional integration: project-tooling), the Copier answers file, memory facts, ADRs, dependency manifests and lockfiles. Edit it to fit the project: it lives under `agents/` (optional integration: sensitive-list), so a change to it is Tier 2 itself. If a project has no list, treat as sensitive: agent instructions and the agent harness, memory facts and ADRs, CI and workflows, the merge policy and its tooling, dependency manifests, project tooling and generator configuration.

## The tool

```
python3 tools/review_tier.py --base <base> [--head <ref>] [--plain-repository] [--json]
```

The tool reads `git diff --numstat` and `git diff --name-status` of `<base>...<head>` (default `origin/main` and `HEAD`) and prints the tier and its reasons. It exits 0 with a tier, or 2 when git or its arguments fail. It reads the project's list of sensitive paths from `.github/sensitive-paths.txt` (optional integration: sensitive-list) when the repository has one, else from `agents/sensitive-paths.txt` (optional integration: sensitive-list); `--sensitive FILE` names another. Where the project lacks the tool or the list, take them as [Tools](review-tiers.md#tools) says.

Who runs it, and when: the builder, only when it finishes at Tier 0 or its charter asks for it (report the result with the evidence); the orchestrator in `orchestrate-work` step 5; the reviewer only when the version changed, or when it finishes by "Land the record, then post the status" in [Finish a review](finish-review.md#land-the-record-then-post-the-status), which is every review with a work item or with a merge policy on GitHub, whether it posts or not: on the head it reviews, then after landing tracked records, as that procedure says. Otherwise the reviewer takes the tier from its brief and makes only the content check, which stands there.

## Running a copy

Run `git fetch origin <default>` first, when there is a remote; without one, write `<default>` for `origin/<default>` here too. `git cat-file -e origin/<default>:tools/review_tier.py` then shows whether the project has its own copy. From a copy inside the repository, take each script and the list out with `git show origin/<default>:<path>` into a fresh folder. The scripts need Python 3.13 or newer; run them with `python3 -I -B` from the reviewed checkout, with the arguments the commands here and in [Finish a review](finish-review.md#the-status) show. A tool that stops because Python is too old still counts as existing: run it with a newer Python, and with none, compute the tier by hand and treat doubt as Tier 2.
