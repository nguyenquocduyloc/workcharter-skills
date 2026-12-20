# Method: metamorphic-testing

**Trigger:** A change touches components without a single exact-answer oracle: eval graders, text extractors, order-independent classifiers, prompt templates, or heuristic checks.

## Procedure

1. Define 3–5 metamorphic relations as `(input_transform, expected_output_relation)` pairs:
   - Invariance: permuting file order, whitespace, comments, or benign wording preserves the verdict or tier.
   - Monotonicity: adding a sensitive path or larger diff never lowers a tier; adding a failing check never turns fail into pass.
   - Sensitivity: negating a required rule or removing required evidence flips pass to fail.
2. Execute baseline and transformed inputs through the component under test.
3. Compare outputs programmatically against the expected relation (equality, ordering, or flip).
4. Record any violation with the exact `(source_input, follow_up_input, output_1, output_2)` tuple.
5. Act per role: builders retain regression tests for violated relations, while reviewers remain read-only in a disposable copy and report violated tuples as regression cases without editing tracked files.

## Evidence

Table of metamorphic relations tested, transformed inputs, and pass/violation outcomes.

## Failure signal

Any invariance, monotonicity, or sensitivity violation (such as verdict flipping under benign rephrasing or tier dropping when sensitive paths are added).
