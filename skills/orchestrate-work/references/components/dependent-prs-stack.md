# GitHub stack

Use the existing integration branch as default only if the gate accepts it. No `done`, success or merge until a layer targets the default branch with only its own change.

1. Same repository only. Use stacks where already used or supported by the gate. Never where the shipped `merge_guarded.py` is required. This grants no authority. Apply the project merge procedure to every layer.
2. The bottom targets the default branch. Each higher layer targets the one below. That alone makes a chain. Create the stack with `POST /stacks` under `repos/{owner}/{repo}`, `pull_requests` bottom first.
3. Before each merge verify membership and order with `GET /stacks/{number}`. Merge the bottom unmerged layer alone, only when open and ready. A higher one takes those below with it. The normal endpoint returned 403. Use `PUT /pulls/{number}/merge-async` with the reviewed head as `sha`, never `bypass_rules`. Set `merge_method` to `merge`: with squash or rebase, wait for the parent instead of stacking.
4. While pending, poll `GET /pulls/{number}/merge-async/{uuid}`. Stop on failure. `enqueued` is not merged. Verify `merged: true`, the reviewed head and the default target.
5. Fetch heads. On the next layer, if any, verify and merge the default target. Require the landed parent. If HEAD is unchanged, make an empty commit or stop. Push the new head for fresh CI and review. An empty commit lifts no block.
6. After any lower push, merge upward through every layer before proceeding. Stale layers can look mergeable.
7. A closed bottom blocks the rest. On rejection, stop if any affected layer is queued. Unstack with `POST /stacks/{number}/unstack`. Verify removal before rebuilding by [chain rule 4](dependent-prs-chain.md). Reopen only if closed by mistake.

**Tried**, 2026-12-22, three layers: merge commit, squash, bottom push and closure, upward merges.

**Not tried:** empty commits, `sha` (documented), integration branches, rule 5's merge, rule 7's rebuild, squash after upward merges, rulesets, required checks, merge queues, forks, website buttons.
