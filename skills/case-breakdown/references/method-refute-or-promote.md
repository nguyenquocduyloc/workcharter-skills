# Method: refute-or-promote

**Trigger:** Always runs in review whenever a reviewer drafts any candidate blocker or major finding (code or rule text) before reporting.

## Procedure

1. For each candidate finding, switch to a cold adversarial stance whose goal is to disprove the finding rather than defend it.
2. Re-read the exact referenced file and lines on the reviewed head (and base commit if claiming a regression) to verify what the code or text actually says.
3. Attempt to build a concrete counterexample: run a minimal failing command or test for code, or trace an actual workflow scenario for rule text.
4. Check whether an existing guard, caller invariant, test, or higher-precedence rule already prevents the alleged failure.
5. Promote findings backed by verified source lines and an unrefuted reproduction or static proof; retract disproved or unverified candidates. Keep unresolved credible safety or data-loss concerns with their scenario or static argument. Apply the [quality-level decision table](components/quality-levels.md) to the retained findings.

## Evidence

Per-candidate disposition (`PROMOTED` with reproduction or static proof, `HOLD` when the decision table requires it, with scenario or static argument stated, or `REFUTED` with reason).

## Failure signal

Any reported blocker or major contradicted by execution, or lacking exact file/line verification plus a reproduction or static proof — other than an unresolved credible safety or data-loss hold with its scenario or static argument stated.
