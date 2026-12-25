# Place: GitHub

Pull request, head, SHA, diff and status mean what they say.

- **Unit:** one pull request, on its own branch from the default branch, in its own worktree.
- **Version:** the full head SHA. A push ends the review.
- **Compare:** the pull request's diff against the default branch.
- **Checks:** the project's required checks on that SHA, and the project's own tests.
- **Tier:** from the diff, as step 5 opens it.
- **Record:** the work item's own record where the project tracks items. Otherwise the pull request description: you copy the reviewer's entry into it unchanged, with the full SHA, because the reviewer does not write there. The same entry goes into the hand-back.
- **Test reports:** the commands and their results stand in the record: in the entry in the description, or in the item's own record. A report file is only a working copy, in a folder outside every checkout; others cannot open it, so never name its path as evidence.
- **Units that depend on each other** (control level "Dependent work"): when a pull request depends on one that is not merged yet, follow "Dependent pull requests" in `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol). Without that file, wait for the merge while other work can go on, and mark a tracked item `blocked` on it; only when waiting would stall the work (nobody in this run or team has other work that can go on; a builder takes that from its brief or asks), use the [GitHub stack](../components/dependent-prs-stack.md) where the project already uses stacks or its merge gate supports them, but never where merges must go through the shipped `merge_guarded.py`; else the [plain chain](../components/dependent-prs-chain.md). With a head on a fork, or where pull requests land by squash or rebase, always wait. Edits that overlap the parent's, hand-maintained shared files and decision-record restatements always wait too. All this waiting is for a run in which something merges: where nothing merges during your run, units that are each right alone but touch the same files or change what the other reads may be built side by side, as the same line in the [Git place file](git.md) says.
- **Hand back:** the pull request link and the full SHA, with the rest of step 10.
- **Undo:** before a merge, close the pull request. After a merge, `git revert -m 1 <merge-sha>` on a new branch.

## Gates that may be missing

| Missing here | What happens |
|---|---|
| Rules that mention this workflow (there are no root rules, or they were read and name neither a merge policy nor `agent-review`) | Work under the repository's own rules, still with a separate builder and reviewer above Tier 0. Post no status, commit no workflow files, and hand back, or merge as [Without a merge policy](../merge.md#without-a-merge-policy) says. Write the pull request in plain words |
| A merge policy you can read (a file or lookup failed) | Post no status, merge nothing, hand back the verdict and head |
| CI, or required checks | The project's own tests on the exact SHA stand in for them. The evidence is the command and its result. Say that there is no CI. This is for the review only: a merge still needs what `merge.md` asks for |
| The merge guard | Under a policy, `merge-work` is the route. With neither, merge nothing and hand back |
| The reviewed-files manifest | Step 7 of the landing procedure decides whether one is needed, and what happens without a tool |
| A reviewer or builder charter | The limits in the brief template hold on their own |
| The review-tier tool or the sensitive list | This skill's copy from a trusted installation, else by hand with doubt as Tier 2 |
| A work tracker | No item. The criteria stand in the pull request description |
