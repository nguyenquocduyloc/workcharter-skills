# The fix loop

The lead reads this at step 7 of [the skill](../SKILL.md), except after a clean `pass`.

## In every round

1. Apply the [quality-level decision table](components/quality-levels.md) to the pinned head: check that the evidence in the entry is what the level asks for and belongs to that version. A tester's or cold reader's older result counts only when the entry names its version and the fix could not affect it. If something is missing, the verdict is not a pass. Append one consolidated verdict per round to the same review record, including the pinned head, its number for this goal, targeted thread ids and finding tags. Per-lens results feed that verdict. Preserve ranks.
2. **Before the next fix,** ask for each blocking finding what else is broken for the same reason; the fix brief answers in one line. When the lines added outside tests have doubled since round 1, or a rule goes beyond the goal, cut, split, or say why in one line.
3. Before the first fix of any parser, grader or validator finding, check its threat model and contract. For Fix, send the builder the thread, location and proposed fix. After one failed fix, start no further fix round without its [look-up](components/look-it-up.md) line. Scratch-test the proposal only if uncertain, risky or disputed, outside the worktree, and remove it afterwards. The reviewer never edits the worktree except its review notes and record landing through `finish-review.md`.
4. **Minors.** Below `polished`, fix a minor only when it is a typo, a broken link or formatting, in a batch that fixes a blocking finding anyway. A changed word in a rule is no typo. The project or the confirmed brief may ask for more, for example that all minors are fixed.
5. For a fix, pin the new head, recompute the tier and re-review; the reviewer finishes again as its brief says. The block under [Later rounds](#later-rounds) goes into that brief. When patching stops, you are the lead that [When patching stops](components/quality-levels.md#when-patching-stops) names: apply it within the brief and your role's authority, with the row "Patching stops" of the [control levels](components/control-levels.md), and carry the count into every new brief. When a check does not end in time and the reviewer reports without a verdict, go on with other work. When you were spawned, your parent places the question it asks for. In Dispatch mode, escalate the stalled work to your parent or the user.
6. **When patching stops because a cause returned,** first write a root note of at most one page: why the fix did not hold, every copy of the rule or state of the code, and what happens in each. A fresh session that gets only the note and the text or code looks for a missed case. The note helps you choose among the ways that section names. It adds no round and no other way.

If the person says yes to the batch of minors offered after a `pass`, change exactly what the reviewer worded and nothing else. That is a new version: the checks run again and the same reviewer confirms the difference.

## Later rounds

Add this block to the reviewer's brief from round 2 on:

```
- This round covers the fix, what calls it, the open findings, the red lines on the whole change, and missing evidence.
- Findings still open: <thread ids>. Finding <id> has come back: look for the whole class, not only the known cases. States to try: <...>. What you find there blocks only as “What is enough” in the quality-level decision table allows.
- Tag each blocking finding by root cause: `new`, `recurrence of thread Tn`, or `introduced by fix round r` with a short reference to the earlier thread or change. If a fix regresses within a recurring thread, keep its thread id and record both tags when first reported. Preserve its introduction round on later recurrences.
- Tests, checks and CI run on this exact version. A tester or cold reader repeats only what the fix could affect; name the version of each older result.
- Red-line findings that wait for the person: <thread ids, or none>. They stay open, and your verdict stays `blocking`, unless `<orchestrate-work>/references/components/what-lifts-a-block.md` says otherwise. One closed with nothing fixed still waits: post no `success`, even on a `pass`, until the person has decided.
- The version changed, so compute the tier again: in Git as `<orchestrate-work>/references/review-tiers.md` says for this kind of repository, in a folder by the harm if the result is wrong.
```

## Holds and disputes

- **A hold ends** when a fresh review of the current version confirms that every red-line defect is remedied; the reviewer's next round is one. Then the merge policy applies again.
- **It waits for the person** when a finding was dismissed with nothing fixed, when harm lies outside the change (a published secret), or when a permission is missing. Until they decide, no agent merges and nobody posts a `success`, even on a `pass`: the merge guard would let it through. The finding stays open and the verdict `blocking`, unless [What lifts a block](components/what-lifts-a-block.md) says otherwise.
- **Only the builder with evidence, or a reviewer, may dispute a finding, never the lead.** Only for a genuinely disputed finding, Orchestrate mode may ask a fresh, qualified reviewer to adjudicate from the contract, head diff and finding. Each finding is adjudicated once and goes over in the reviewer's own words. Withhold prior verdicts and arguments. The landing reviewer reads the whole record. In Dispatch mode, report the dispute to your parent. Adjudication cannot buy another fix round.
- Whoever posts a status finds the rules for a `blocking` verdict in `references/finish-review.md`, under "Post a verdict". A lead that holds a grant reads it at every `blocking` verdict: over a stale success it may have to hand the pull request back.

## Older defects

[Findings](findings.md#severity-and-verdict) says what is older. With a person there, do what the [control level](components/control-levels.md) says, but ask at first sight, in private, when it concerns data loss, security or authority. With nobody there, do what the grant says, else leave a note in the report, the dangerous ones first and never described in public.
