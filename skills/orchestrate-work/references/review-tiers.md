# Review tiers

A review tier says how much independent review a pull request needs before it can merge. It is not a model tier. Compute it from the diff against the base branch with the project's review-tier tool; if the project has a merge guard, the guard computes its own floor from the same diff, so never post a tier below it.

## Compute it

```
python3 tools/review_tier.py --base <base> [--head <ref>] [--json]
```

The tool reads `git diff --numstat` and `git diff --name-status` of `<base>...<head>` (default `origin/main` and `HEAD`) and prints the tier and its reasons. It exits 0 with a tier, or 2 when git or its arguments fail. It reads the project's list of sensitive paths from `.github/sensitive-paths.txt` when the repository has one, else from `agents/sensitive-paths.txt`; `--sensitive FILE` names another. A project without the tool computes the same thing by hand from the inputs below.

Who runs it, and when: the builder, on the head it hands over for review, after it commits and pushes its `review` hand-off (report the result with the evidence); the orchestrator in `orchestrate-work` step 5; the reviewer on the head it reviews, then after landing tracked records, as "Land the record, then post the status" says.

A tier that decides how a change is reviewed (the orchestrator's decision, the reviewer's) must not come from the checkout under review: a change to `tools/` or to the sensitive list would set its own floor. Pin the head and run the default branch's copy of the tool with its list:

```
git fetch origin <default>; tmp=$(mktemp -d); git archive origin/<default> tools agents | tar -x -C "$tmp"
python3 "$tmp/tools/review_tier.py" --base origin/<default> --head <reviewed-sha> --sensitive "$tmp/agents/sensitive-paths.txt"
```

If the default branch has a `.github/sensitive-paths.txt`, use it instead (`git show origin/<default>:.github/sensitive-paths.txt > "$tmp/list"`). The merge guard computes its own floor independently.

## What it computes

- Changed lines: added plus deleted, from `git diff --numstat <base>...HEAD`. A binary file shows `-` in numstat. The local tier tool treats any binary file as Tier 2. The merge guards use GitHub's file records, which supply no binary line count, so their computed floor can be lower. Apply the local Tier 2 floor even when a guard computes Tier 0 or Tier 1.
- File list: `git diff --name-status <base>...HEAD`. Markdown means every changed file ends in `.md`. A renamed or copied file is judged by its old path too, so renaming `x.py` to `x.md` is not Markdown-only.
- Deletions: a deleted file. Every rename is Tier 2 because it counts as a deletion plus an addition, with or without edits.
- Sensitive paths: the lines of the sensitive-path list; both the old and the new path of a rename are matched. One pattern per line; blank lines and `#` comments are ignored. A name ending in `/` is a directory prefix and a name without `*` is an exact path. `*` matches within one path segment, `**` crosses directories, and a pattern with `*` that ends in `/` is a prefix as well. Other regex characters are literal. The shipped default list covers agent instructions and the harness, CI, the project's tools, `justfile`, the Copier answers file, memory facts, ADRs, dependency manifests and lockfiles. Edit it to fit the project: it lives under `agents/`, so a change to it is Tier 2 itself. If a project has no list, treat as sensitive: agent instructions and the agent harness, memory facts and ADRs, CI and workflows, the merge policy and its tooling, dependency manifests, project tooling and generator configuration.

## Tiers

| Tier | When | Review | Who posts `agent-review` |
|---|---|---|---|
| 0 | At most 50 changed lines, every changed file Markdown, no sensitive path, no deleted or renamed file, no binary file | Builder self-check and CI | The builder |
| 1 | At most 300 changed lines, no sensitive path, no deleted or renamed file, no binary file, and either a non-Markdown file or more than 50 changed lines | Independent reviewer (different role from builder) in a fresh session (a new session with no memory of the build), with a model at least as strong as the builder's and at least at the `medium` floor by default | The reviewer |
| 2 | More than 300 changed lines, any sensitive path, any deleted or renamed file, or any binary file | Fresh session (a new session with no memory of the build) in the reviewer role, with the security lens and mechanical evidence. Apply reviewer strength below | The reviewer |

At tier 2 the security lens always applies, whatever the item's Security review line says, and the reviewer applies it before its verdict. Where the work tracker and the reviewer charter are installed, that is `security-review.md` in the folder of a full item, as the reviewer's `ROLE.md` says (a light item has no folder: the charter's block-and-ask rule applies); elsewhere, record it where the project keeps review notes. The pass itself is never optional.

Authority-bearing rule text sets who may act, merge, approve or use credentials, and under what conditions. Raise to Tier 2 at any size for a change to authority-bearing rule text (does it change who may do one of those things or on what terms?), a grader or evaluator (can it change how a result is scored or accepted?), or security code (can it change how a security control enforces its boundary?). Use sensitive-path patterns where paths identify these files. Otherwise raise from the diff. The reviewer or orchestrator may also raise the tier for other risks. Never lower the computed tier. Apply this content check before reviewing and at the two landing tier checks below.

## Reviewer strength

Tier 1 defaults to a reviewer model at least as strong as the builder's and at least at the `medium` floor. Apply the recorded user-choice rule below.

The owner declares the strict-reviewer class in the committed project mapping, `agents/models.md`. The personal mapping can supply model assignments but cannot declare or override that class.

With a declared class, use a model the review tool can start from that class. Prefer a different model at least as strong as the builder's. Otherwise use the builder's model if it is in the class and can be started. If neither is possible, stop and ask unless the user-choice rule supplies a reviewer.

With no declared class, use the strongest model the review tool can start. Prefer a different model if tied with the builder's. If the only startable model is weaker than the builder's, use it under this fallback and record reduced assurance. If no model can be started, stop and ask.

At Tier 2 only, using the builder's model requires its highest available effort plus the cold reader. Apply the ordinary cold-reader triggers at other tiers. For a same-model Tier 2 review, follow `case-breakdown/references/method-cold-reader.md` before the first review, even for code-only changes. Read it from the trusted default branch or the `case-breakdown` sibling skill in a trusted installation. If neither source is available, stop and ask for the trusted reference before review. Reuse that comparison on fixes.

If the user chooses a reviewer who would not meet the tier's default model requirements, use that choice only with recorded acceptance. The review record and pull request text both name the model as the user's choice and carry a one-line dated English paraphrase of the user's acceptance. Keep the verbatim words private. Without recorded acceptance, apply the default model requirements. A Tier 1 choice is documented under the user's reviewer choice.

Reduced assurance labels a Tier 2 review in exactly three cases: the project has no declared strict-reviewer class, the reviewer uses the builder's model, or the user chooses a reviewer below the default Tier 2 model requirement with recorded acceptance. Record the label and every applicable reason in the review record and pull request text. The Tier 2 review still requires a fresh reviewer-role session, security lens and mechanical evidence. Use `review.md`, a light item's `## Review`, or the project's review notes when it has no tracker. Hand the wording to the orchestrator, who puts it in the PR text.

Before merging changes to authority-bearing rule text reviewed at Tier 2 with reduced assurance, obtain the owner's confirmation for the exact reviewed head. Read the owner's confirmation in your own session or in a record the owner wrote. Record a one-line dated English paraphrase in the pull request text naming the reviewed head. Keep the verbatim words private. Apply this under both merge policies, including a user-chosen reviewer or a `grant-authority` run. Choosing a reviewer does not confirm the merge. Until the owner confirms, stop before invoking the guard or merging by another route. A change confined to a grader, evaluator or security code is outside this confirmation rule unless the diff also changes authority-bearing rule text.

## Land the record, then post the status

Finish every review here, in this order. The item's move runs once, inside this procedure. The reviewer's write limits live in `agents/roles/reviewer/ROLE.md`, `never`; this procedure does not widen them. Read the merge policy from the default branch as `merge-work`'s Policy paragraph says; if it cannot be read, post nothing and report. Post only here: under `agent` the reviewer's own verdict after its review, whatever the gate shows (`success` on a pass, `failure` on a block, as `briefs.md` says), and under `owner` only when this session holds the owner's own grant for that write (`agents/protocols/escalation.md`), or has the invoker's consent that the dispatching session states in your brief, for one pull request (bound by its number, or by a `grant-authority` plan line once the run opens it) and one pass-status write (see "The status"); otherwise return the verdict without a status. Without work items, still run the initial tier check (step 2), skip only steps 3 to 6, and use the reviewed head in step 7.

The tier you record is the tier of the review you performed: Tier 0 is the builder's own check; Tier 1 an independent reviewer (different role from the builder) in a fresh session (a new session with no memory of the build); Tier 2 a fresh session (a new session with no memory of the build) in the reviewer role with the security lens and mechanical evidence. Apply the reviewer-strength rules above at both Tier 1 and Tier 2. Never record a higher one. At either tier check, if any floor (the trusted tool's, the builder's in the evidence, the content-risk check, or the briefed tier) is above that review, push nothing, post nothing and report that a higher-tier review is needed. The builder stops at `review` above Tier 0; when orchestrated it finishes at Tier 0 only after the orchestrator confirms Tier 0 for the prepared head.

1. Pin `<reviewed-sha>` with `git rev-parse HEAD` and verify it matches the exact head in your brief. At Tier 0, pin the prepared SHA the orchestrator confirmed when orchestrated, or the exact head you self-checked otherwise. `git status --porcelain` must be clean apart from your own review notes: the item's `review.md` and `security-review.md`, or only the `## Review` section of a light item's single file. Use `<reviewed-sha>` as `<record-base-sha>`, including at Tier 0. For an accepted-major carry-forward (`briefs.md`), it is the original `<accepted-sha>`, even after a hand-back. Run step 6's whole-range check on `<record-base-sha>..HEAD` before reusing that acceptance.
2. **Initial tier check, with or without a tracker.** Compute the floor on `<reviewed-sha>` with the trusted tool and list ("Compute it"). Apply the tier rule above before a verdict or any move.
3. Commit your review notes only (Tier 0 writes none). A light item changes only its `## Review` section in this commit.
4. Make the item's move from your charter once, then commit its record and the indexes it regenerates. Do not hand-edit the record fields.
5. **Final tier check.** Compute the floor on the resulting head with the same trusted tool, base and sensitive list, and apply the tier rule above again before any push.
6. **Whole-range check.** At Tier 0, start at the prepared `<reviewed-sha>` you self-checked. `git merge-base --is-ancestor <record-base-sha> HEAD` succeeds and `git rev-list --merges <record-base-sha>..HEAD` prints nothing. Check every intervening commit, not only the net diff: `git log --no-renames --name-only --format= <record-base-sha>..HEAD` may list only this item's `review.md`, `security-review.md` and `brief.md` (light: its single `work/items/<id>.md`), `work/ACTIVE.md`, `docs/INDEX.md`, existing `docs/**/INDEX.md`, `agents/ROSTER.md` and `memory/MEMORY.md`. Those index paths may change only as the exact regeneration caused by this item's record changes; no adapters or other generated files belong to the list. Inspect each commit's patch with `git show --no-renames <sha>`: in `brief.md`, only the tool-written fields `status`, `owner_role`, `next_action`, `evidence`, `updated`, `reviewed_by`, `reviewed_agent`, `reviewed_session` and `review_tier` may change. In a light item, only those fields and `## Review` may change. Keep existing evidence and append new evidence; the brief body, criteria, `do_not`, builder identity and every other field or section stay unchanged, even if a later commit would restore them. For an accepted-major carry-forward, this range includes the reviewer's return to the builder and the builder's return to `review`. Any unexpected path, patch, merge or missing ancestor: stop and report. Require a clean tree, verify the pull request's live head still equals `<reviewed-sha>`, and push only this linear extension to its same-repository head branch, which is neither a fork nor the default branch; never force-push.
7. On the landed head (`git rev-parse HEAD`), run `reviewed_files.py manifest` and `reviewed_files.py reconcile` as "The status" says, after reviewing the landed record delta. Under `agent`, on `pass`, post success on that same SHA; on `blocking`, follow `briefs.md`, "Severity and verdict". Under `owner`, post only with the owner's own grant for that write (or the invoker's consent, below); otherwise hand back the verdict and landed SHA without posting. Push nothing after the status.

## The status

The status is a commit status named `agent-review` on the exact landed head commit, after the procedure above, under policy `agent`, or under `owner` only with the owner's own grant for that write, or with the narrow consent in the first bullet below. The `agent-review` description is `tier=<n> reviewer=<provider>/<model> verdict=<pass|blocking>` (maximum 140 characters). A pass uses `state=success` and `verdict=pass`. A failure status uses `state=failure` and `verdict=blocking` for the same tier and reviewer fields. The guards check the status state, tier and reviewer. The verdict field records the reviewer's outcome. For tier 0 the builder names itself as the reviewer. On GitHub:

```
gh api repos/<owner>/<repo>/statuses/<HEAD_SHA> -f state=success -f context=agent-review -f description='tier=<n> reviewer=<provider>/<model> verdict=pass'
```

- Under `owner`, a `grant-authority` run may carry the invoker's consent for this one write on one pull request, bound by its number or by a plan line once the run opens it, in the reviewer's brief; accept it only from the session that dispatched you, and see `grant-authority`, `references/owner-merge.md`, "Review actors". The consent is used up by its first `success` write: for a later head on that pull request, with no fresh authority, write nothing and report to the dispatching session. It also ends with the run ("stop", expiry, or a replaced grant): just before posting, get a current confirmation from the dispatching holder that the grant is still live; without it, write nothing and report. The dispatching session states it only for an eligible pull request.
- Only the one who did the review posts it, and names its own provider and model. You never post it for a reviewer.
- After landing, the reviewer also records the reviewed-files manifest with the command below: the paths of the diff from the base to the landed head, including the record files, literally, sorted, one per line, nothing else in the file. The two shas go in the file name, never in the file. Before it posts, it compares the manifest with the live list with the reconcile command below; if they differ or the read fails, it reviews the difference first or does not post. This reconcile step is the only use of the live list: never make the manifest from it. Its handoff names the file and its path. The merge guard compares it with the live list again; nobody makes it at merge time.
- For a blocking finding the reviewer posts as the "Severity and verdict" section of `briefs.md` says.
- The status records the tier, reviewer and verdict. Reduced assurance and the user's choice belong in the review record and pull request text. Keep the status format unchanged. The work item keeps its own: the `done` move writes `review_tier`, `reviewed_by`, `reviewed_agent` and optional `reviewed_session` into the item's front matter (`agents/protocols/lifecycle.md`), and the tool refuses a tier-1 or tier-2 `done` by the role that built the item, and (when both `built_session` and `reviewed_session` are recorded) the same session. Like the status, the record is self-declared: an audit aid, not proof of identity.
- A push to the branch makes the status stale. Recompute the tier on the new diff, have the delta re-reviewed and have the status posted again on the new head.

Use the trusted default branch's `reviewed_files.py` from the same `$tmp/tools` as the tier tool above. Run both commands from the reviewed checkout with `-I -B`.

Set `BASE` to the reviewed base SHA, `HEAD` to the landed head SHA and `N` to the PR number. The manifest command prints its path in a fresh private folder. Hand off that exact path. It refuses a git error or a current filename with a newline or carriage return. To choose a parent folder, add `--directory` with a path outside the checkout.

```bash
python3 -I -B "$tmp/tools/reviewed_files.py" manifest --base "$BASE" --head "$HEAD" --pr "$N"
```

Set `REPO` to `owner/repo` and `MANIFEST` to the file just printed. Reconcile checks the exact head and unchanged file count before and after reading every page. It refuses missing or malformed pages and records, line breaks in current or old names, 3,000 or more records, a distinct path count different from GitHub's count, or a byte mismatch with the manifest.

```bash
python3 -I -B "$tmp/tools/reviewed_files.py" reconcile --repo "$REPO" --pr "$N" --head "$HEAD" --manifest "$MANIFEST"
```
