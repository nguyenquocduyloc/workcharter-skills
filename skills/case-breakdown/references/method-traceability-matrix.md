# Method: traceability-matrix

**Trigger:** A change implements a decision record, issue specification, security invariant, or multi-step plan with three or more explicit requirements.

## Procedure

1. List each discrete requirement ("must", "must not", exit code, refusal condition) from the originating plan or spec with a short ID (`R1..Rn`).
2. For each ID, record the exact enforcing file and line in the diff (code, CI workflow, or rule text).
3. Record the exact automated check or test (`file::test_name` or CI job) that fails if that requirement is violated.
4. Classify each row as mechanically enforced, rule-text only, or unaddressed.
5. Flag any unaddressed requirement, any mechanically testable rule left without a check, and any unrequested scope in the diff.
6. Re-verify line numbers and test names after the final fix pass so references match the current head.

## Evidence

Compact `Req ID | Enforcement (file:line) | Verification (check/test) | Status` table.

## Failure signal

Any mandatory requirement left unaddressed, any testable invariant missing an automated check, or a stale/non-existent test citation.
