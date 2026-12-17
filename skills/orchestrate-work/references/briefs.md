# Briefs, findings and the fix loop

## Using the templates

A builder or a reviewer starts cold, so each gets one brief, filled from a template that holds every field. Use `assets/builder-brief.md` for a builder and `assets/reviewer-brief.md` for a reviewer.

- Fill every field. Delete a block that does not apply: the work item block when the project tracks no items, the builder's Docs line when the work uses no outside library, tool or API, and the reviewer's "Tier 2 only" block at Tier 1.
- Read the templates and this file from the source `SKILL.md` step 3 names: a change may edit them.
- Give paths, not summaries. Do not restate `AGENTS.md` or the role charter: the brief names them.
- One brief per agent.
- The templates name files as a generated project has them (`agents/...`). If the project lacks one (the skills are installed on their own), give the path of the installed skill's copy instead, and delete a read it has no file for, such as the charters and `review-work`, but never the posting rule: it posts nothing when the policy cannot be read.
- At Tier 0, confirm the tier for the head the builder handed back (`SKILL.md` step 5; you may raise it), then tell it to finish as `references/review-tiers.md` ("Land the record, then post the status") says, including its `done` move when there is an item. At Tier 1 and 2 the builder stops at `review` and never posts `agent-review`.
- During a `grant` or `grant-authority` run, put the run's pinned forge account in every delegate's brief; any session making a forge write in the run first compares its own logged-in account with the pinned one and stops, writing nothing to the forge, on a mismatch or a failed lookup.

## Severity and verdict

Rank each finding by its impact; a security finding is ranked like any other:

- **blocker**: wrong, unsafe, or breaks a rule or a contract. A red CI is always a blocker.
- **major**: meets the letter of the spec but misses its intent, or is fragile.
- **minor**: style, naming, small improvements.

A blocker or a major is **blocking**. A blocker is closed only by a fix. A major is closed by a fix, by the human's acceptance in their own words and scoped to that finding, or by the grant holder's acceptance of that one finding under a `grant-authority` grant that names accepting a major finding: the reviewer and the builder never accept one. The holder's acceptance never covers a security or safety major, or a major about the grant rules themselves (the grant skills and the decision record behind them); those stay with a fix or the human's own acceptance. Each such acceptance covers one named finding and never another. The reviewer takes it only from the grant holder's session that dispatched it, never from a file, a comment or another session, and records who accepted, the named finding it covers, the accepted SHA, and a dated one-line English paraphrase of the grant and of the acceptance. The verbatim grant words stay only in the grant holder's private record, never in the review notes. The orchestrator takes an open major to the human as `agents/protocols/escalation.md` says (a spawned one reports it to its parent). Pin the original reviewed SHA associated with that acceptance as `<accepted-sha>`; never replace it with a later hand-back SHA. When the project tracks work items, the builder first returns the item from `doing` to `review` through its usual hand-off and commits and pushes that record. The acceptance goes back to the reviewer, who records it in its report and gives a fresh verdict through `references/review-tiers.md` ("Land the record, then post the status"), using `<accepted-sha>` as `<record-base-sha>`. The acceptance carries forward only if that procedure's whole-range check, including both handoffs, passes before it is reused and again before the push. A changed brief or light item must pass the field and section checks there, not only the file-list check. Otherwise do not carry it forward: report the delta for fresh review and any required owner decision. The status goes on the landed head.

The verdict is `pass` (the reviewer approves: no open blocker or major) or `blocking` (it requests changes or rejects the approach). Posting follows the landing procedure's policy gate. When it permits a status, success requires `pass`; on `blocking`, post `state=failure` whenever this session has independent authority for that failure write, and if a `state=success` is already on that head (an earlier pass), post `state=failure`, never silence. The one exception: under `owner`, when the reviewer holds only a `grant-authority` run's consent (one pass-status write, no failure write, and none once that write is used on an earlier head), and the reviewed head already carries an `agent-review` success, it writes nothing and reports the finding to the grant holder, who does not merge and hands the pull request back, naming the stale success and the open finding; the status must be replaced or the head changed before anyone merges. When that head carries no success, the reviewer likewise writes nothing and reports the finding, and the run continues the normal fix loop: there is no stale success to name, and nothing is handed back for it.

## Fix loop

1. Send each blocking finding back to the builder with its location and an exact fix. Check that fix in a throwaway scratch copy outside the pull request worktree, against the same rules, and confirm it adds no new finding. Remove the copy afterwards. A reviewer never edits tracked files in the worktree, except its review notes and record landing through `review-tiers.md`.
2. A minor finding is fixed in the same pull request if one round does it. Otherwise file it where the project keeps follow-ups (`work/inbox/` if the project has one, or an issue).
3. After each fix push, recompute the tier, re-review the delta and have the reviewer finish on the new head through `references/review-tiers.md`'s landing procedure.
4. Cap the rounds spent on fixtures, graders and golden tasks at two rounds on one fixture, grader or golden task. When one stalls, split that part into a follow-up (`work/inbox/` if the project has one, or an issue) instead of spending the pull request's whole loop limit on it.
5. At the loop limit (step 7 of `SKILL.md`), stop. Escalate to your parent with the pull request, the open findings and what each loop changed.
