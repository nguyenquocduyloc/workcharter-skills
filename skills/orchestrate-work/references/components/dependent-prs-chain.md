# Plain chain

The child pull request targets the parent's branch. Use the existing integration branch as default only if the gate accepts it. Keep all project gates. Only where pull requests land by merge commit. Get authority before changing shared state.

1. Never retarget the child before the parent merges.
   - With automatic branch deletion (required by the shipped guard), verify GitHub retargeted the child to the default branch.
   - Otherwise retarget every child after the merge and before manual deletion. API deletion, `git push --delete` and `gh pr merge --delete-branch` closed children. To recover, restore the branch at its old head, reopen and retarget the child.
2. If the parent landed by squash or rebase, rebuild by rule 4. After retargeting, fetch and merge the default branch. Verify the child contains the landed parent. If HEAD is unchanged, make an empty commit or stop. Push the new head for fresh CI and review. An empty commit lifts no block. A base change alone started no run.
3. When the parent gets a fix, merge its branch into the child and push.
4. If the parent is rejected, keep the branches. Never revert it on the child. Its commits would stay in history.
   - Rebuild each descendant from the default branch after its surviving dependencies merge. On a fresh branch replay only its own changes. Check the patch against the old child diff, including merge resolutions. Stop if unsure.
   - `git merge-base --is-ancestor <rejected-head> HEAD` must exit 1.
   - Open a new pull request for fresh review before closing the old child. Delete no branch with open children.
   - A parent that comes back is like any other pull request.
5. No `done`, success or merge until the child targets the default branch with only its own change.

**Tried** on GitHub, 2026-12-22, one parent and child: merge commit, automatic deletion, a parent fix. One child rebuilt only in local git.

**Not tried:** empty commits, deeper chains, siblings, integration branches, rebase, rewritten parents, rulesets, required checks, merge queues, forks, website buttons, other forges.
