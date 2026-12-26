---
when: A change needs another one that is not merged yet
checked: 2026-12-22
---
# A change that needs another one

## Usual way
Wait for the first change to be merged and do other work meanwhile. A change that edits the same lines, or comes from a fork, always waits. When there is no other work and no rule of the project forbids it, build the second on the first one's branch:

1. Open its pull request against the first one's branch. Leave it pointing there until the first is merged. Until then do not merge it, call it finished or post a review status.
2. When the first gets a fix, merge that branch into the second.
3. After the first is merged, check that the second now points to the default branch, take in the default branch, and push. Then CI and the review look at what will really land. If nothing changed, make an empty commit: changing the target alone started no CI run.

## What went wrong before
- **Deleting the first branch too early closes the second pull request.** This happened with a deletion through the API, with `git push --delete` and with `gh pr merge --delete-branch`. Never delete an unmerged branch that an open pull request points to. After the merge, point the second to the default branch first. To recover, restore the branch at its old commit, reopen, then change the target.
- **Squash or rebase:** the second still holds the old commits of the first and can silently undo a change on the default branch. Wait for the first instead. If it has already landed that way, bring the second's own changes over to a fresh branch, as below.
- **The first is turned down:** do not revert it inside the second. Start a fresh branch from the default branch, bring over only the second's own changes, compare them with the old difference, and open a new pull request before you close the old one. Keep both old branches. Stop if you are unsure what belongs to which.

## GitHub stacks
Only where the project already uses them, and never where merges have to go through `tools/merge_guarded.py` (optional integration: merge-guard): it refuses them. A stack allows nothing extra. Each layer needs its own checks, review and yes.
- Create it with `POST /repos/{owner}/{repo}/stacks`, `pull_requests` from the bottom up. Check the order with `GET .../stacks/{number}` before each merge.
- Merge only the lowest open layer: a higher one takes those below with it. The normal merge call answered 403. `PUT .../pulls/{number}/merge-async` with `merge_method: merge` worked. Give the reviewed commit as `sha` (documented, not tried), and never use `bypass_rules`. Poll until it says `merged: true`; `enqueued` is not merged. Check the merged commit and its target, and stop at any failure.
- After a push to a lower layer, or a merge of one, take it in upwards through every layer, then check and review the next one again. A stale layer can look ready.
- A closed bottom layer blocks the rest. Stop if one is queued. Take the stack apart with `POST .../stacks/{number}/unstack`, check that it worked, then go on as for a first change that is turned down.

## Integration branches
Use one only where the project already has it and its merge check accepts it. The shipped script accepts only the default branch.

## What was tried
GitHub, 2026-12-22: one pair and one stack of three, merge commits, automatic branch deletion. Bringing changes over to a fresh branch was tried only in local Git. Not tried: the empty commit, required checks and rulesets, longer chains, integration branches, forks, merge queues, other forges.
