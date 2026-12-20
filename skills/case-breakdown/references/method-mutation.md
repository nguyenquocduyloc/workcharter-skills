# Method: mutation

**Trigger:** A change adds or modifies a rule, check, or test that a test can pin (validators, classifiers, rule assertions, or testable specifications). For docs-only changes or projects without a test suite, mutation is not loaded, so it can never block one.

## Procedure

1. Identify each new or changed rule, branch condition, threshold, or pinned assertion in the diff.
2. In a disposable scratch copy outside the worktree (never in the working tree), mutate one rule or assertion at a time: negate a condition, shift a threshold by 1, or delete a required check.
3. Confirm the unmutated scratch baseline passes first.
4. For each mutant outside step 5, run the targeted test command and record whether at least one test fails.
5. For every new or changed test check (an individual assertion or grader check), mutate or reverse the rule it guards and run the targeted test command. Count the mutant as killed only if that specific check fails.
6. Delete the scratch copy afterwards; builders add missing negative/boundary assertions for any surviving mutant, while reviewers remain read-only and report each surviving mutant as a failing regression case without editing tracked files.

## Evidence

List of tested mutants (what was changed), baseline pass, and the failing test name or, for step 5, the guarded check and its outcome.

## Failure signal

Any valid mutant that survives under the applicable criterion in step 4 or 5.
