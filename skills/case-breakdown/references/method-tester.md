# Method: tester

**Trigger:** [Review method selection](selection.md#review-methods).

## Procedure

1. Choose representative real tasks and state the expected outcomes before running them.
2. Give a fresh session the same task inputs for the result and the old way. Withhold the build history and expected winner. If there is no predecessor, compare with the existing manual workflow or doing nothing.
3. Ask the tester to perform both workflows and record observable outcomes, friction and any failures. Use safe test data and keep changes isolated.
4. Compare evidence against the brief and rank reproducible gaps.
5. Reuse results on fixes only for unaffected tasks. Repeat affected comparisons on the reviewed head.

## Evidence

Task, versions, tester model, observed results for both workflows and comparison.
## Failure signal

A real task fails, the new result regresses, or the required comparison is missing.
