# Findings

The reviewer, or the builder at Tier 0, reads this to rank findings and give the verdict, the lead at step 7 of [the skill](../SKILL.md).

## Severity and verdict

Rank each finding by its impact and tag each blocking finding by finding thread judged by root cause: `new` with thread id `Tn` and introduction round `r`. In a later round your brief names the other tags. A security finding is ranked like any other. A finding's rank is the reviewer's, and the orchestrator never downgrades a major to a minor (it may escalate, split or, in Orchestrate mode, have what somebody else disputes adjudicated blind). At `hardcore` and `extreme` the user settles the ranks of ordinary faults as [Who ranks a fault](components/quality-levels.md#who-ranks-a-fault) says. Say for each finding whether it is on a red line of the decision table.

- **blocker**: wrong, unsafe, or breaks a rule or a contract. A red CI is always a blocker, unless the check is older.
- **major**: meets the letter of the spec but misses its intent, or is fragile.
- **minor**: style, naming, small improvements.

Use the [quality-level decision table](components/quality-levels.md) to decide what blocks and what becomes an accepted defect.

**Older** means that the same input, or the same check, fails in the same way on the base: show both results. An older defect, also one on a red line, resolves to Record, unless the change makes it newly reachable, wider or relied on. A secret that the change touches or relies on is never older. An older red check is reported once; it neither sends the version back nor blocks, unless the change makes it worse. A merge gate that needs it green stays shut.

**A finding about a test** ranks by its consequences for the result. Only where the project's root rules on the default branch or the confirmed brief say so, a test-only improvement resolves to Record once the required behaviour is independently shown to work. Mandatory checks, required comparisons, new tests that fail on the base and red lines stay. A loosened test is no improvement.

A tester or cold reader reports, the reviewer ranks. Rank their remarks like any other finding.

A record, a commit, a status and a pull request text can be read by others. For a security or data-loss finding they name the file and the kind of defect, never how to provoke it. The reviewer gives the reproduction to its parent in private.

What closes a blocking finding, and what never does, is in [What lifts a block](components/what-lifts-a-block.md): read it before any verdict on work that already has a `blocking` one or needs the user's consent.

## Fix loop

Now in [The fix loop](fix-loop.md).
