# Method: diff-base-vs-head

**Trigger:** A change refactors existing code or scripts, modifies template questions/rendering, or edits a CLI tool that must preserve existing behavior outside documented deltas.

## Procedure

1. Identify entry points and callers that reach lines modified by the diff.
2. Construct 5–15 targeted inputs covering both untouched paths (expecting identical output) and changed paths (expecting the documented delta).
3. Run the same inputs against an isolated checkout of the base commit and the current head.
4. Diff exit codes, stdout/stderr, and generated file trees between base and head.
5. Classify every behavioral difference as intended (matching the brief) or an unintended regression.

## Evidence

Input list and base-vs-head output/tree diff summary with every behavioral delta classified.

## Failure signal

Any behavioral divergence on an untouched path, unexpected exit-code change, or template output delta not explained by the brief.
