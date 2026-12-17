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

- Changed lines: added plus deleted, from `git diff --numstat <base>...HEAD`. A binary file shows `-`: it counts as over the limit.
- File list: `git diff --name-status <base>...HEAD`. Markdown means every changed file ends in `.md`. A renamed or copied file is judged by its old path too, so renaming `x.py` to `x.md` is not Markdown-only.
- Deletions: a deleted file. A rename counts as a deletion plus an addition, so it is Tier 2.
- Sensitive paths: the lines of the sensitive-path list; both the old and the new path of a rename are matched. One pattern per line; blank lines and `#` comments are ignored. A name ending in `/` is a directory prefix and a name without `*` is an exact path. `*` matches within one path segment, `**` crosses directories, and a pattern with `*` that ends in `/` is a prefix as well. Other regex characters are literal. The shipped default list covers agent instructions and the harness, CI, the project's tools, `justfile`, the Copier answers file, memory facts, ADRs, dependency manifests and lockfiles. Edit it to fit the project: it lives under `agents/`, so a change to it is Tier 2 itself. If a project has no list, treat as sensitive: agent instructions and the agent harness, memory facts and ADRs, CI and workflows, the merge policy and its tooling, dependency manifests, project tooling and generator configuration.

## Tiers

| Tier | When | Review | Who posts `agent-review` |
|---|---|---|---|
| 0 | About 50 changed lines or fewer, every changed file Markdown, no sensitive path, no deleted file | Builder self-check and CI | The builder |
| 1 | About 300 changed lines or fewer, no sensitive path, no deleted file. Any short non-Markdown change is at least tier 1 | Independent reviewer, same vendor as the builder, fresh context | The reviewer |
| 2 | More than 300 changed lines, or any sensitive path, or any deleted or renamed file | Reviewer from a different vendor than the builder, plus a security lens | The reviewer |

At tier 2 the security lens always applies, whatever the item's Security review line says, and the reviewer applies it before its verdict. Where the work tracker and the reviewer charter are installed, that is `security-review.md` in the folder of a full item, as the reviewer's `ROLE.md` says (a light item has no folder: the charter's block-and-ask rule applies); elsewhere, record it where the project keeps review notes. The pass itself is never optional.

You may raise a tier, for example for a change that is short but risky. You never lower one.

## Land the record, then post the status

Finish every review here, in this order. The item's move runs once, inside this procedure. The reviewer's write limits live in `agents/roles/reviewer/ROLE.md`, `never`; this procedure does not widen them. Read the merge policy from the default branch as `merge-work`'s Policy paragraph says; if it cannot be read, post nothing and report. Post only here: under `agent` the reviewer's own verdict after its review, whatever the gate shows (`success` on a pass, `failure` on a block, as `briefs.md` says), and under `owner` only when this session holds the owner's own grant for that write (`agents/protocols/escalation.md`), or has the invoker's consent that the dispatching session states in your brief, for one pull request (bound by its number, or by a `grant-authority` plan line once the run opens it) and one pass-status write (see "The status"); otherwise return the verdict without a status. Without work items, still run the initial tier check (step 2), skip only steps 3 to 6, and use the reviewed head in step 7.

The tier you record is the tier of the review you performed: Tier 0 is the builder's own check; Tier 1 an independent same-vendor reviewer in a fresh context; Tier 2 a different vendor than the builder plus the security lens. Never record a higher one. At either tier check, if any floor (the trusted tool's, the builder's in the evidence, or the briefed tier) is above that review, push nothing, post nothing and report that a higher-tier review is needed. The builder stops at `review` above Tier 0; when orchestrated it finishes at Tier 0 only after the orchestrator's decision for the head it handed back.

1. Pin `<reviewed-sha>` with `git rev-parse HEAD`, the exact head in your brief (Tier 0: the builder's committed `review` hand-over). `git status --porcelain` must be clean apart from your own review notes: the item's `review.md` and `security-review.md`, or only the `## Review` section of a light item's single file. Normally `<record-base-sha>` is `<reviewed-sha>`. For an accepted-major carry-forward (`briefs.md`), it is the original `<accepted-sha>`, even after a hand-back. Run step 6's whole-range check on `<record-base-sha>..HEAD` before reusing that acceptance.
2. **Initial tier check, with or without a tracker.** Compute the floor on `<reviewed-sha>` with the trusted tool and list ("Compute it"). Apply the tier rule above before a verdict or any move.
3. Commit your review notes only (Tier 0 writes none). A light item changes only its `## Review` section in this commit.
4. Make the item's move from your charter once, then commit its record and the indexes it regenerates. Do not hand-edit the record fields.
5. **Final tier check.** Compute the floor on the resulting head with the same trusted tool, base and sensitive list, and apply the tier rule above again before any push.
6. **Whole-range check.** `git merge-base --is-ancestor <record-base-sha> HEAD` succeeds and `git rev-list --merges <record-base-sha>..HEAD` prints nothing. Check every intervening commit, not only the net diff: `git log --no-renames --name-only --format= <record-base-sha>..HEAD` may list only this item's `review.md`, `security-review.md` and `brief.md` (light: its single `work/items/<id>.md`), `work/ACTIVE.md`, `docs/INDEX.md`, existing `docs/**/INDEX.md`, `agents/ROSTER.md` and `memory/MEMORY.md`. Those index paths may change only as the exact regeneration caused by this item's record changes; no adapters or other generated files belong to the list. Inspect each commit's patch with `git show --no-renames <sha>`: in `brief.md`, only the tool-written fields `status`, `owner_role`, `next_action`, `evidence`, `updated`, `reviewed_by`, `reviewed_agent` and `review_tier` may change. In a light item, only those fields and `## Review` may change. Keep existing evidence and append new evidence; the brief body, criteria, `do_not`, builder identity and every other field or section stay unchanged, even if a later commit would restore them. For an accepted-major carry-forward, this range includes the reviewer's return to the builder and the builder's return to `review`. Any unexpected path, patch, merge or missing ancestor: stop and report. Require a clean tree, verify the pull request's live head still equals `<reviewed-sha>`, and push only this linear extension to its same-repository head branch, which is neither a fork nor the default branch; never force-push.
7. On the landed head (`git rev-parse HEAD`), record the reviewed-files manifest and reconcile it with the live list as "The status" says, after reviewing the landed record delta. Under `agent`, on `pass`, post success on that same SHA; on `blocking`, follow `briefs.md`, "Severity and verdict". Under `owner`, post only with the owner's own grant for that write (or the invoker's consent, below); otherwise hand back the verdict and landed SHA without posting. Push nothing after the status.

## The status

The status is a commit status named `agent-review` on the exact landed head commit, after the procedure above, under policy `agent`, or under `owner` only with the owner's own grant for that write, or with the narrow consent in the first bullet below. Its description is `tier=<0|1|2> reviewer=<vendor>/<model> verdict=pass`, and it is at most 140 characters. For tier 0 the builder names itself as the reviewer. On GitHub:

```
gh api repos/<owner>/<repo>/statuses/<HEAD_SHA> -f state=success -f context=agent-review -f description='tier=<n> reviewer=<vendor>/<model> verdict=pass'
```

- Under `owner`, a `grant-authority` run may carry the invoker's consent for this one write on one pull request, bound by its number or by a plan line once the run opens it, in the reviewer's brief; accept it only from the session that dispatched you, and see `grant-authority`, `references/rules.md`, "Review actors". The consent is used up by its first `success` write: for a later head on that pull request, with no fresh authority, write nothing and report to the dispatching session. It also ends with the run ("stop", expiry, or a replaced grant): just before posting, get a current confirmation from the dispatching holder that the grant is still live; without it, write nothing and report. The dispatching session states it only for an eligible pull request.
- Only the one who did the review posts it, and names its own vendor and model. You never post it for a reviewer.
- After landing, the reviewer also records the reviewed-files manifest with the command below: the paths of the diff from the base to the landed head, including the record files, literally, sorted, one per line, nothing else in the file. The two shas go in the file name, never in the file. Before it posts, it compares the manifest with the live list with the reconcile block below; if they differ or the read fails, it reviews the difference first or does not post. This reconcile step is the only use of the live list: never make the manifest from it. Its handoff names the file and its path. The merge guard compares it with the live list again; nobody makes it at merge time.
- For a blocking finding the reviewer posts as the "Severity and verdict" section of `briefs.md` says.
- The status is the pull request's record. The work item keeps its own: the `done` move writes `review_tier`, `reviewed_by` and `reviewed_agent` into the item's front matter (`agents/protocols/lifecycle.md`), and the tool refuses a tier-1 or tier-2 `done` by the role that built the item, and (when both agents are recorded) the same agent at tier 1 and the same vendor at tier 2. Like the status, the record is self-declared: an audit aid, not proof of identity.
- A push to the branch makes the status stale. Recompute the tier on the new diff, have the delta re-reviewed and have the status posted again on the new head.

The reviewed-files manifest: run this with `bash` in your checkout after landing, with `BASE` set to the reviewed base SHA, `HEAD` to the landed head (without a tracker, the unchanged reviewed head), and `N` to the pull request number. It makes a fresh private folder (`mktemp -d`) under `MANIFEST_DIR` (default `${TMPDIR:-/tmp}`; if you set it, it must be outside the checkout), so no other review can write to it, writes the manifest there and prints its path: hand off that exact path. It runs Python with `-I -B`, so nothing in the checkout is imported and no bytecode is written. It reads `git diff --name-only -z`, so quotes, backslashes and tabs in a name stay literal. It stops on a git error and on a current filename holding a line break, which no manifest can list (a rename's old path is not in the manifest), and then removes the folder and leaves no manifest:

```bash
# reviewed-files manifest: run it with bash; set BASE, HEAD and N first (MANIFEST_DIR is optional).
set -euo pipefail
dir=$(mktemp -d "${MANIFEST_DIR:-${TMPDIR:-/tmp}}/reviewed-files.XXXXXX")
out="$dir/reviewed-files-$N-$BASE-$HEAD.txt"
python3 -I -B - "$BASE...$HEAD" > "$out" <<'PY' || { rm -rf "$dir"; exit 1; }
import subprocess, sys
names = subprocess.run(["git", "diff", "--name-only", "-z", sys.argv[1]], check=True, capture_output=True).stdout.split(b"\0")[:-1]
if any(b"\n" in name or b"\r" in name for name in names):
    sys.exit("a current filename holds a line break, so no manifest can list it")
sys.stdout.buffer.write(b"".join(name + b"\n" for name in sorted(names)))
PY
echo "manifest: $out"
```

The reconcile step: run it with `bash` and `REPO`, `N`, `HEAD` (the landed head you cleared) and `MANIFEST` set. It reads the pull request, every page of its live file list as GitHub sent it, and the pull request again; a read that fails makes it exit non-zero, never report a match. It checks what the merge guard checks: the pull request's head is the landed head in both reads and its `changed_files` count did not change; at least one page came back; each record has a filename, and a renamed or copied file its old path; no filename or old path holds a line break, which would otherwise pose as two reviewed paths; there are fewer than 3,000 records (GitHub stops listing there, so a longer list cannot be complete); and the distinct names number `changed_files`. Only then does it write one name per line, sort and compare:

```bash
# reviewed-files reconcile: run it with bash; set REPO (owner/repo), N, HEAD (the landed head) and MANIFEST first.
set -euo pipefail
work=$(mktemp -d "${TMPDIR:-/tmp}/live-files.XXXXXX")
trap 'rm -rf "$work"' EXIT
read_pr() { gh api "repos/$REPO/pulls/$N" > "$work/$1" || { echo "ERROR: cannot read the pull request" >&2; exit 1; }; }
read_pr before.json
gh api --paginate "repos/$REPO/pulls/$N/files?per_page=100" > "$work/pages.json" ||
  { echo "ERROR: cannot read every page of the live list" >&2; exit 1; }
read_pr after.json
python3 -I -B - "$work" "$HEAD" <<'PY' | diff - "$MANIFEST"
import json, sys
work, head = sys.argv[1], sys.argv[2]
counts = []
for name in ("before.json", "after.json"):
    pr = json.load(open(f"{work}/{name}", encoding="utf-8"))
    if not isinstance(pr, dict) or not isinstance(pr.get("head"), dict) or pr["head"].get("sha") != head:
        sys.exit(f"ERROR: the pull request's head is not the reviewed head {head}")
    count = pr.get("changed_files")
    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        sys.exit(f"ERROR: the pull request's changed_files is {count!r}, not a count")
    counts.append(count)
if counts[0] != counts[1]:
    sys.exit("ERROR: the pull request's changed_files count changed while it was read")
text, decoder, at, pages, names = open(f"{work}/pages.json", encoding="utf-8").read(), json.JSONDecoder(), 0, 0, []
while text[at:].strip():
    page, at = decoder.raw_decode(text, len(text) - len(text[at:].lstrip()))
    pages += 1
    if not isinstance(page, list):
        sys.exit("ERROR: a page of the live list is not a list of files")
    for item in page:
        if not isinstance(item, dict):
            sys.exit("ERROR: a page of the live list holds a record that is not a file")
        name, old = item.get("filename"), item.get("previous_filename")
        if item.get("status") in ("renamed", "copied") and not (isinstance(old, str) and old):
            sys.exit(f"ERROR: {name!r} is {item.get('status')} but has no old path")
        old = old if old is not None else ""
        if not (isinstance(name, str) and name) or not isinstance(old, str) or any(c in name + old for c in "\r\n"):
            sys.exit(f"ERROR: the live list holds a file record this check cannot compare: {item!r}")
        names.append(name.encode("utf-8"))
if not pages:
    sys.exit("ERROR: no page of the live list came back")
if len(names) >= 3000:
    sys.exit("ERROR: 3000 or more files: GitHub stops listing there, so the list cannot be complete")
if len(set(names)) != counts[0]:
    sys.exit(f"ERROR: GitHub listed {len(set(names))} distinct files, but the pull request changes {counts[0]}")
sys.stdout.buffer.write(b"".join(name + b"\n" for name in sorted(names)))
PY
echo "MATCH: the live list is the reviewed list"
```
