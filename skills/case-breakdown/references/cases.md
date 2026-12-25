# Case table contract and lifecycle

## Table format (`T-c`)

Use these exact eight columns in order:

`ID | Area | Risk | Status | Case | Expected | Enforced | Check`

- IDs are `CB-01`, `CB-02`… They never encode the area and are never reused or renumbered. Keep rows in ID order.
- Pipes are unpadded, with exactly 8 cells per row. Put a backslash before each literal pipe, including inside code.
- Use `—` for an absent value; never leave a blank cell. Do not add a tally line.

## Fields and risk

- `Area`: stable slug from [selection](selection.md) (a core slug or `<lens>.<subarea>`).
- `Case`: the trigger ("when …").
- `Expected`: the observable outcome, citing its decision id.
- `Risk`:
  - `high`: irreversible, security, privacy or secrets, authority, money, legal, safety, or material third-party harm.
  - `normal`: covers other material cases.
- Only blocker or major cases enter the table. Use "Severity and verdict" in `agents/skills/orchestrate-work/references/findings.md` (optional integration: orchestrate-work) if available. Otherwise use these ranks. A blocker is wrong, unsafe or breaks a rule or contract. A major meets the letter but misses the intent or is fragile. A minor is a small improvement. Apply the [quality-level decision table](components/quality-levels.md) to the result.

## Statuses

- `ask-owner`: an owner decision is owed; blocks Confirm.
- `coverage gap`: the expected outcome is known but coverage is not planned; it must be planned before the work is handed off.
- `planned`: a concrete enforcing place or check is named.
- `covered`: the evidence has been verified against the source. Verify every cited rule, file and test against the source before marking a row `covered`.
- `excluded`: out of scope or infeasible, with a reason.

Advisor-decided choices are not a status. They live in the plan's Advisor-decided section, and the row's `Enforced` cell cites that id.

## Coverage and independent checks

- High-risk rows need both an enforcing rule (`Enforced`) and an independent check (`Check`). Normal rows need one.
- `Check` is any independent verification derived from the expected behaviour, not from the implementation: a test, recalculation, inspection, user task, pilot or reconciliation. It must say what is checked and what result fails. It must be runnable without the row's author. A bare sign-off is not enough.
- Non-code plans (such as a policy, budget or campaign) satisfy `Check` with non-code independent checks rather than marking every high-risk row `excluded` — for example, a policy walkthrough against edge cases, an independent budget recalculation or reconciliation, or a user task or pilot with explicit pass/fail criteria.

## Keyed notes, exclusions and swap test

- Put keyed notes below the table for every `ask-owner`, `coverage gap` and `excluded` row: the question, the plan or the reason.
- An owner's acceptance of an `excluded` row never waives a hard rule and never closes a real blocker.
- Run a swap test to catch generic rows: a row that could be pasted unchanged into another project needs a concrete subject, condition and result.

## Freeze, row targets and split gate

- The table freezes at Confirm. Existing rows are never silently edited; new IDs are appended and reported.
- When briefing other agents, copy the clean table as written; the plan already keeps secrets out.
- Row targets: 6–12 (long), 10–20 (hardcore), 15–30 (extreme). They are signals, never quotas: do not pad, and do not merge distinct cases to dodge a split.
- More than 30 real blocker or major rows forces a split before Confirm.

## Measurement

Classify each accepted finding as one of: a selection miss; an investigation miss; a verification miss; outside the checklist; changed scope. Report fix rounds, final-gate rounds, unique blocker and major findings (also per 100 changed lines), and the total effort.
