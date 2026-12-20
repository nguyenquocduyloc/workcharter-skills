# Method: pairwise

**Trigger:** Optional method triggered when a change adds or alters multi-option configuration spaces (template questions, exclusions, CLI flag combinations, or CI matrices with three or more independent parameters).

## Procedure

1. List the changed or interacting parameters and 2–4 representative discrete values per parameter (including defaults and edge modes).
2. Generate a 2-wise covering array with a small script or library so every pair of parameter values appears together in at least one test case.
3. Filter out documented invalid combinations and include 1–2 negative cases confirming invalid combinations fail cleanly.
4. Execute every row of the covering array (for example, template generation plus strict checks or CLI runs).
5. Record pass/fail per combination in a disposable run; builders add tests for interaction failures, while reviewers remain read-only and report failing combinations without editing tracked files.

## Evidence

Parameter value table, generated pairwise matrix (row count vs full product), and pass/fail results.

## Failure signal

Any valid parameter pair causing rendering, validation, or execution failure, or an undocumented invalid combination passing silently.
