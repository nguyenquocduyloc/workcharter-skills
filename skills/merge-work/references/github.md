# GitHub specifics for merge-work

Read this when the project is on GitHub. Nothing here is required elsewhere. `gh api` (REST) works where `gh pr` subcommands (GraphQL) are blocked. Replace `<o>/<r>` with owner and repo, and `<n>` with the PR number.

## Commands

- Files the PR changes, to read (never to make the reviewed-files manifest from): `gh api --paginate repos/<o>/<r>/pulls/<n>/files --jq '.[].filename'`
- State, base, head, origin and mergeability: `gh api repos/<o>/<r>/pulls/<n> --jq '{state, draft, base: .base.ref, head: .head.sha, fork: ((.head.repo.full_name // "") != .base.repo.full_name), mergeable_state}'`. `clean` can merge; `behind`, `blocked`, `dirty` and `unstable` cannot yet. `fork: true` means a pull request from a fork.
- Checks on that head commit: `gh api --paginate repos/<o>/<r>/commits/<sha>/check-runs --jq '.check_runs[] | [.name, .status, .conclusion] | @tsv'`, and commit statuses, every page, newest first: `gh api --paginate repos/<o>/<r>/commits/<sha>/statuses --jq '.[] | [.context, .state, .description] | @tsv'`. This lists every status ever posted: only the newest line whose context is `agent-review`, compared without regard to case as the guard does, counts, even when it is a failure and an older `success` is still listed below it. The `<sha>` must be the PR's current head. Read every page: a page that fails to load makes the read fail, never pass.
- Record the owner's grant on the PR (policy `owner`, an ordinary grant): `gh api repos/<o>/<r>/issues/<n>/comments -F body=@file`. A `grant` or `grant-authority` run comments only on its own pull requests, and never on a named pull request it did not open.
- Merge commit, under `agent` only when the default branch has no `tools/merge_guarded.py`, under `owner` after an ordinary grant (never in a `grant` or `grant-authority` run, which merges only through the guard recipe or hands the pull request back): `gh api -X PUT repos/<o>/<r>/pulls/<n>/merge -f merge_method=merge -f sha=<head sha>`. With `sha` set to the head you checked, GitHub refuses the merge if the branch moved after your checks.

## The bootstrap

Two blocks in this file are run, never pasted from your checkout: the merge-policy check and the merge-guard recipe. An item branch can carry an older or edited copy of this file, so both are taken from the verified default-branch commit, and only what they print decides the merge route. This bootstrap is the one executable part you do not take from the trusted commit, so it is kept short enough to read before you run it. Save it to a file outside your clone, read it, then run `bash <file> check` (the merge-policy check) or `bash <file> merge` (the merge-guard recipe) from anywhere in your clone.

It takes the repository and its current default branch together from `gh repo view`, encodes the branch name for the REST path as the guard does, requires the fetched commit (`FETCH_HEAD`) to be the one GitHub reports, reads this file at that commit into a private folder, requires exactly one complete block for the step you named (opened with a bash fence, holding at least one command, closed), runs it with `bash`, passing the verified sha as `BOOT_SHA` so the block refuses if the default branch moved since, and exits with the block's code. Every failure exits 1:

```bash
# merge-guard bootstrap: read it, then run it with bash from your clone: `bash <file> check` or `bash <file> merge`.
set -euo pipefail
die() { echo "ERROR: $*" >&2; exit 1; }
case "${1:-}" in
  check) mark="# merge-policy check:" ;;
  merge) mark="# merge-guard recipe:" ;;
  *) die "name the step: check (the merge-policy check) or merge (the merge-guard recipe)" ;;
esac
target=$(gh repo view --json nameWithOwner,defaultBranchRef --jq '"\(.nameWithOwner) \(.defaultBranchRef.name)"') ||
  die "cannot read the repository and its default branch"
read -r repo default <<< "$target"
[ -n "$repo" ] && [ -n "$default" ] || die "gh repo view named no repository or default branch"
ref=$(python3 -I -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe="/"))' "$default") || die "cannot encode $default"
remote=$(gh api "repos/$repo/git/ref/heads/$ref" --jq .object.sha) || die "cannot read $default on $repo"
git fetch --quiet origin "refs/heads/$default" || die "cannot fetch $default from origin"
base=$(git rev-parse --verify 'FETCH_HEAD^{commit}') || die "cannot resolve the fetched commit"
[ "$base" = "$remote" ] || die "origin's $default is $base, but $default on $repo is $remote"
boot=$(mktemp -d "${TMPDIR:-/tmp}/merge-guard-boot.XXXXXX") || die "cannot create a private folder"
trap 'rm -rf "$boot"' EXIT
git show "$base:agents/skills/merge-work/references/github.md" > "$boot/github.md" || die "cannot read the reference at $base"
count=$(grep -c "^$mark" "$boot/github.md") || count=0
[ "$count" = 1 ] || die "the reference at $base holds $count '$mark' blocks, not 1"
awk -v mark="$mark" 'prev == "```bash" && index($0, mark) == 1 { on = 1 } on && /^```$/ { closed = 1; exit }
  on && !/^[[:space:]]*(#|$)/ { commands++ } on { print } { prev = $0 } END { exit !(closed && commands) }' \
  "$boot/github.md" > "$boot/block.sh" || die "the '$mark' block at $base is not a closed bash block with commands"
rc=0
BOOT_SHA="$base" bash "$boot/block.sh" || rc=$?
exit "$rc"
```

## Check origin before reading the policy

`merge-work` reads the merge policy from one captured commit. On GitHub, run this only through the bootstrap above (`bash <file> check`), never from your checkout's copy, from anywhere in your clone. It takes the repository and its current default branch together from `gh repo view`, never from you, fetches that branch once, takes the commit actually fetched (`FETCH_HEAD`, not the tracking ref, which a narrow fetch can leave stale) and stops before reading anything if GitHub reports another commit or the bootstrap read this check at another commit. Then it reads `.copier-answers.yml` from that commit's tree with the guard's own parser (a verbatim copy that a test keeps identical, so it works without the guard too): exactly one supported `merge_policy` declaration, quoted or not, or it stops. It prints the policy and whether the default branch has the guard, both read by that exact sha from the repository root, wherever you run it. With `HEAD_SHA` set to the reviewed head it also prints the tier floor for `<sha>...<head sha>`, computed by that commit's own `tools/review_tier.py` and sensitive list in a private checkout of it, never by your checkout's copies. Every failure exits 1:

```bash
# merge-policy check: run it only through the bootstrap above (`bash <file> check`); it asks gh for the repository.
set -euo pipefail
die() { echo "ERROR: $*" >&2; exit 1; }
[ -n "${BOOT_SHA:-}" ] || die "run the check through the bootstrap above (BOOT_SHA is unset)"
target=$(gh repo view --json nameWithOwner,defaultBranchRef --jq '"\(.nameWithOwner) \(.defaultBranchRef.name)"') ||
  die "cannot read the repository and its default branch"
read -r repo default <<< "$target"
[ -n "$repo" ] && [ -n "$default" ] || die "gh repo view named no repository or default branch"
ref=$(python3 -I -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe="/"))' "$default") || die "cannot encode $default"
git fetch --quiet origin "refs/heads/$default" || die "cannot fetch $default from origin"
sha=$(git rev-parse --verify 'FETCH_HEAD^{commit}') || die "cannot resolve the fetched commit"
github=$(gh api "repos/$repo/git/ref/heads/$ref" --jq .object.sha) || die "cannot read $default on $repo"
[ "$sha" = "$github" ] || die "origin's $default is $sha, but $repo reports $github: stop"
[ "$sha" = "$BOOT_SHA" ] || die "the default branch moved from $BOOT_SHA to $sha after the bootstrap read this check; rerun"
echo "repository: $repo, default branch: $default at $sha"
python3 -I -B - "$sha" <<'PY' || die "no route: read the error above"
import re, subprocess, sys

# The guard's grammar, copied verbatim from tools/merge_guarded.py; a test keeps the copy identical.
ANSWERS_FILE = ".copier-answers.yml"
POLICY_LINE = re.compile(r"""(?:merge_policy|"merge_policy"|'merge_policy'): (agent|owner|'agent'|'owner'|"agent"|"owner")[ \t]*""")
KEY_LINE = re.compile(r"""(["']?)merge_policy\1[ \t]*:""")
YAML_ONLY_BREAKS = ("\x85", "\u2028", "\u2029")
UNSUPPORTED_TOP_LEVEL = ("---", "...", "%", "{", "[", "!", "&", "*", "<<", "|", ">", "@", "`")


def parse_merge_policy(text: str) -> str:
    """The `merge_policy` answer. A candidate is a top-level line (column 0) whose key, quoted or not, is
    `merge_policy`; exactly one must exist, and it must be `merge_policy: agent` or `merge_policy: owner` (the value
    may be quoted). A top-level `?` complex key is refused. Values and indented lines may mention the word.
    ValueError else."""
    if "\ufeff" in text:
        raise ValueError(f"{ANSWERS_FILE} holds a byte-order mark, which could hide a key: save it as plain UTF-8")
    breaks = sorted({c for c in text if c in YAML_ONLY_BREAKS})
    if breaks:
        raise ValueError(f"{ANSWERS_FILE} holds {', '.join(f'U+{ord(c):04X}' for c in breaks)}, which YAML reads as a "
                         "line break and this parser does not: save it with plain line ends")
    lines = re.split(r"\r\n|\r|\n", text)
    if any(line == "?" or line.startswith(("? ", "?\t")) for line in lines):
        raise ValueError(f"{ANSWERS_FILE} uses a complex key (`? `), which the guard does not read")
    if any(line.startswith(UNSUPPORTED_TOP_LEVEL) for line in lines):
        raise ValueError(f"{ANSWERS_FILE} uses a document marker, a directive, a flow collection, a tag, an anchor, "
                         "an alias or a merge key at the top level, which the guard does not read")
    for line in lines:
        quoted = re.match(r"""(["'])(.*?)\1[ \t]*:""", line)
        if line[:1] and line[0] in "\"'" and (not quoted or "\\" in quoted.group(2) or "''" in line.split(":", 1)[0]):
            raise ValueError(f"{ANSWERS_FILE} has a quoted top-level key with an escape ({line.split(':', 1)[0]!r}), "
                             "which the guard does not read")
    candidates = [index for index, line in enumerate(lines) if KEY_LINE.match(line)]
    if len(candidates) != 1:
        raise ValueError(f"{ANSWERS_FILE} has {len(candidates)} top-level merge_policy keys, not exactly one")
    line = lines[candidates[0]]
    match = POLICY_LINE.fullmatch(line)
    if not match:
        raise ValueError(f"the merge_policy line in {ANSWERS_FILE} is {line!r}, not "
                         "`merge_policy: agent` or `merge_policy: owner`")
    following = next((later for later in lines[candidates[0] + 1:] if later.strip(" \t")), "")
    if following[:1] in (" ", "\t"):
        raise ValueError(f"the merge_policy value in {ANSWERS_FILE} continues on an indented line "
                         f"({following.strip()!r}), so it is not the plain value `agent` or `owner`")
    return match.group(1).strip("'\"")


def git(*args: str) -> bytes:
    run = subprocess.run(["git", *args], capture_output=True)
    if run.returncode:
        sys.exit(f"ERROR: git {' '.join(args)} failed: {run.stderr.decode(errors='replace').strip()}")
    return run.stdout


sha = sys.argv[1]
entry = git("ls-tree", "--full-tree", "-z", sha, "--", ANSWERS_FILE).split(b"\0")[0].decode()
if not entry.startswith(("100644 blob ", "100755 blob ")):
    sys.exit(f"ERROR: {ANSWERS_FILE} at {sha} is missing or not a regular file ({entry or 'no entry'})")
try:
    policy = parse_merge_policy(git("cat-file", "blob", entry.split()[2]).decode("utf-8"))
except (UnicodeDecodeError, ValueError) as error:
    sys.exit(f"ERROR: {error}")
guard = git("ls-tree", "--full-tree", "--name-only", sha, "--", "tools/merge_guarded.py")
print(f"merge_policy: {policy}")
print(f"guard: {'present' if guard else 'absent'} at {sha}")
PY
[ -n "${HEAD_SHA:-}" ] || exit 0
dir=$(mktemp -d "${TMPDIR:-/tmp}/merge-floor.XXXXXX") || die "cannot create a private folder"
trap 'git worktree remove --force "$dir/tree" >/dev/null 2>&1 || true; rm -rf "$dir"' EXIT
git worktree add --quiet --detach "$dir/tree" "$sha" || die "cannot check out $sha"
# -I does not clear REPO_ROOT, which review_tier.py reads before the working directory: unset it, so the list is $sha's.
tier=$(cd "$dir/tree" && env -u REPO_ROOT python3 -I -B tools/review_tier.py --base "$sha" --head "$HEAD_SHA" --json |
  python3 -I -c 'import json, sys; print(json.load(sys.stdin)["tier"])') || die "cannot compute the floor at $sha"
echo "floor: tier=$tier for $sha...$HEAD_SHA (tools/review_tier.py and the sensitive list at $sha)"
```

If it stops on the comparison, `origin` is another repository, an unsynchronized fork or out of date: stop (step 7). A synchronized fork passes this check, because it compares commits: the repository you act on is the one `gh repo view` names. If it stops on the policy, the answers file is not one the guard reads: stop (step 7) and tell the owner. Only `guard: absent` from this check, run through the bootstrap, allows the merge command above under `agent`. Keep the sha it prints: it is `<base sha>` in the gate below and in `merge-work`'s steps 3 to 5.

## The gate under policy `agent`

Complete the review checks in `merge-work` step 2 before either merge route. Right before step 8, read the live pull request and the head's checks and statuses with the commands above. Merge only if all of this holds:

- the PR is open, not a draft, its base is the default branch, `fork` is `false` and `mergeable_state` is `clean`;
- `head` is the landed head the reviewer cleared, and the changed files match its reviewed-files manifest, recorded after landing and including the item's record files (`work/items/<id>/`, or a light item's single file): any later push makes the status stale;
- every check run is completed with `success`, `neutral` or `skipped`;
- the newest `agent-review` status on that head is `success`, its description names a tier (`tier=<n>`) and a reviewer, and the tier is not below the floor the merge-policy check prints with `HEAD_SHA` set to the reviewed head: the default branch's own `tools/review_tier.py` and sensitive list, run in a private checkout of `<base sha>` on `<base sha>...<head sha>`. Never use your checkout's copies (an older item branch carries an older list) or `origin/main` (the default branch may have another name, and a stale tracking ref gives the floor of another diff).

Immediately before a merge without the guard, run the check again through the bootstrap with `HEAD_SHA` set: merge only if it prints the same `<base sha>`, `merge_policy: agent`, `guard: absent` and a floor not above the reviewed tier. If the sha, the policy or the guard's presence changed, the route you chose is void: restart at `merge-work`'s Policy step and step 1.

Anything else: stop (step 7). Under `agent`, when the default branch has `tools/merge_guarded.py`, the merge-guard recipe below is the only merge route, never the merge command above. Only without the guard, merge with the pinned merge commit above, and read the pull request again to see that it merged.

## Policy `owner`

The floor of `merge-work` steps 1 and 2 applies here too: run the merge-policy check through the bootstrap with `HEAD_SHA` set to the reviewed head, and compare the floor it prints with the item's `review_tier` or, with no item, with the tier of the review you can name. After the owner's ordinary grant and steps 2 to 6, merge with the pinned merge commit above. This direct route is for ordinary (non-skill) grants only: a `grant` or `grant-authority` run never uses it, and merges only through the guard recipe, as `merge-work` step 8 says, or hands the pull request back. For an ordinary grant, running the merge-guard recipe with `OWNER_GRANTED=1` is an optional extra machine check: the guard refuses under a trusted `owner` policy unless it is told the grant exists, and it cannot check the grant itself.

## The merge guard

With the `github` module the project has `tools/merge_guarded.py`. It checks the gate above from GitHub itself, plus `check` completed `success`, and reads `merge_policy` and the sensitive-path list from the default branch's head commit, never from the pull request or your checkout. Right before the merge it reads the default branch and the pull request again. Then it merges with a merge commit pinned to the head, ending the message with `Merged-under: merge_policy=<policy>`, and verifies the result.

The default branch decides whether the project has the guard, never the item branch: a pull request that adds, edits or removes it does not change how it is merged. Run the guard only through the recipe below, run by the bootstrap above (`bash <file> merge`), which takes it from the verified default-branch commit, never from the item branch's copy of this file. Set `PR`, `HEAD_SHA` and `REVIEWED_FILES` as the recipe says first.

The recipe checks again that the fetched `origin/<default>` is the default-branch head that GitHub reports for the target repository (a synchronized fork passes, because commits are compared), makes a fresh private folder, checks out that commit there, copies in the reviewer's manifest, runs the guard with `python3 -I -B` (no `PYTHONPATH`, user site or current folder; no bytecode writes), removes the folder and exits with the guard's own exit code. The Python installation and its system site are trusted prerequisites. The target repository is the one `gh repo view` names: if your clone has a fork as a remote, set it first with `gh repo set-default <owner>/<repo>`; pointed at a fork, the recipe reads, checks and merges in that fork only. Set `PR`, `HEAD_SHA` (the landed head the reviewer cleared) and `REVIEWED_FILES`, the manifest the reviewer recorded after landing (`orchestrate-work`'s `references/review-tiers.md`); never generate it at merge time. Under `owner`, after the grant, also set `OWNER_GRANTED=1`. The bootstrap above runs it (`merge`):

```bash
# merge-guard recipe: set PR, HEAD_SHA, REVIEWED_FILES (and OWNER_GRANTED=1 under owner, after the grant).
# Every setup failure exits 1; exit 4 means only that the default branch has no guard.
set -euo pipefail
trap 'echo "ERROR: a setup step failed" >&2; exit 1' ERR
die() { echo "ERROR: $*" >&2; exit 1; }
[ -n "${PR:-}" ] || die "set PR to the pull request number"
[ -n "${HEAD_SHA:-}" ] || die "set HEAD_SHA to the landed head sha"
[ -n "${REVIEWED_FILES:-}" ] || die "set REVIEWED_FILES to the manifest the reviewer recorded after landing"
[ -f "$REVIEWED_FILES" ] || die "the reviewed-files manifest $REVIEWED_FILES does not exist"
[ -n "${BOOT_SHA:-}" ] || die "run the recipe through the bootstrap above (bash <file> merge; BOOT_SHA is unset)"
case "${OWNER_GRANTED:-}" in
  "" | 0) grant="" ;;
  1) grant="--owner-granted" ;;
  *) die "OWNER_GRANTED must be 1 (the owner granted this merge), 0 or unset" ;;
esac
target=$(gh repo view --json nameWithOwner,defaultBranchRef --jq '"\(.nameWithOwner) \(.defaultBranchRef.name)"') ||
  die "cannot read the repository and its default branch"
read -r repo default <<< "$target"
[ -n "$repo" ] && [ -n "$default" ] || die "gh repo view named no repository or default branch"
ref=$(python3 -I -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe="/"))' "$default") || die "cannot encode $default"
remote=$(gh api "repos/$repo/git/ref/heads/$ref" --jq .object.sha) || die "cannot read $default on $repo"
git fetch --quiet origin "refs/heads/$default" || die "cannot fetch $default from origin"
base=$(git rev-parse --verify 'FETCH_HEAD^{commit}') || die "cannot resolve the fetched commit"
[ "$base" = "$remote" ] || die "origin's $default is $base, but $default on $repo is $remote: origin does not hold that commit, or it moved; fix origin and run again"
[ "$base" = "$BOOT_SHA" ] || die "the default branch moved from $BOOT_SHA to $base after the bootstrap read this recipe; rerun"
if git cat-file -e "$base:tools/merge_guarded.py" 2>/dev/null; then
  :
elif listing=$(git ls-tree --full-tree --name-only "$base" -- tools/merge_guarded.py) && [ -z "$listing" ]; then
  echo "NO-GUARD: origin/$default has no tools/merge_guarded.py; merge through merge-work instead" >&2
  exit 4
else
  die "cannot look up tools/merge_guarded.py at origin/$default"
fi
dir=$(mktemp -d "${TMPDIR:-/tmp}/merge-guard.XXXXXX") || die "cannot create a private folder"
cleanup() { git worktree remove --force "$dir/tree" >/dev/null 2>&1 || true; rm -rf "$dir"; }
trap cleanup EXIT
git worktree add --quiet --detach "$dir/tree" "$base" || die "cannot check out $base"
cp "$REVIEWED_FILES" "$dir/reviewed-files.txt" || die "cannot copy the manifest"
trap - ERR
rc=0
(cd "$dir/tree" && python3 -I -B tools/merge_guarded.py $grant "$PR" "$HEAD_SHA" "$dir/reviewed-files.txt") || rc=$?
case "$rc" in
  0 | 1 | 2 | 3) ;;
  *) echo "ERROR: the guard ended with code $rc; treat it as exit 3 and check the pull request by hand" >&2; rc=3 ;;
esac
trap - EXIT
cleanup
exit "$rc"
```

- Exit 0: merged; the PR reads merged into the default branch, the merge commit has two parents, the branch is deleted and `check` is green on the merge commit.
- Exit 2: refused, nothing merged; the `REFUSE:` line says why: stop (step 7). If it says something moved during the checks, run the recipe again.
- Exit 1: a setup step of the recipe failed (the guard did not run), or the guard's read or call failed before the merge; read the pull request before retrying, because a failed merge call may still have merged. A `gh` that wants a login exits 4 itself; the recipe reports that as 1.
- Exit 3: the merge call went through, but a check after it failed or a response was unexpected. Do not retry: check the branch and the default branch's CI by hand and tell the owner. The recipe also reports any exit code the guard never uses as 3.
- Exit 4: only when the default branch's tree has no `tools/merge_guarded.py`: under `agent`, merge through `merge-work` as without the `github` module.
- Prerequisites: the guard refuses before it merges when the default branch is not `main` (the shipped workflow runs push CI only there), and when **Automatically delete head branches** is off and the token can read that setting. It cannot see a hidden deletion setting or a disabled or edited push workflow: those show up only after the merge, as exit 3 (`docs/dev/how-to/protect-the-repo.md`).
- Source consistency check: the guard compares its own file, `review_tier.py` and `_lib.py` with the default branch's head and refuses if they differ. It runs after Python imported them, so it detects a run from the wrong checkout; the fresh checkout of the trusted commit and `-I` are what keep a pull request's code out.
- It never approves, never posts a status and never reads a secret. It cannot tell who posted `agent-review`, and it cannot see the owner's grant.

## Make the gate real (for the owner)

`merge-work` is instructions, and an agent can be wrong or manipulated. These settings make the repo refuse a bad merge whatever an agent does. `docs/dev/how-to/protect-the-repo.md` applies the first one.

1. Protect the default branch: require a pull request and the `check` status. Under policy `agent`, also require the `agent-review` status.
2. Under policy `owner` with a second account that can approve: require an approval and review from code owners. Put the handles in `.github/CODEOWNERS` and uncomment its lines; the `*` line covers `tools/`, `.github/`, `agents/` and `AGENTS.md`. Dismiss stale approvals when new commits are pushed.
3. Require branches to be up to date, or use a merge queue. With a queue, add `merge_group:` next to `pull_request:` in `.github/workflows/check.yml`; without it the required check never reports and merges stall.
4. Allow merge commits only, if that is the project's rule.
5. Give no agent token admin or bypass rights.
6. Under policy `agent`, GitHub cannot prove who posted `agent-review`: any token that can write commit statuses can post it, for its own change too. The description is the audit record; read it, and compare it with the reviewer's own report.
