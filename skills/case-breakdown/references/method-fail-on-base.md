# Method: fail-on-base

**Trigger:** A change adds or modifies tests, assertions, or bug fixes in a project with a test suite. Not triggered when no test suite exists or on docs-only edits with no test changes.

## Procedure

1. Export or check out a clean copy of the base commit in a disposable temporary directory (never mutate the active branch).
2. Copy only the new or changed test files (or test changes) onto that base checkout without copying the implementation changes.
3. Run the targeted test command on that base tree.
4. Verify the new or changed tests fail for the expected reason (missing feature or reproduced bug), not due to an unrelated import or syntax error.
5. Clean up the temporary directory and record the observed base-commit failure output.

## Evidence

Command run on the base checkout and the failing test output showing failure for the intended reason.

## Failure signal

Any new or changed test that passes on the base commit (tautological or non-discriminating test) or fails only due to setup/import noise.
