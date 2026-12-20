# Method: hazop-deviation

**Trigger:** A change creates or modifies a multi-step pipeline, CI workflow, shell script, hook, or multi-step agent procedure.

## Procedure

1. List the sequential steps and artifacts passed between them (inputs, exit codes, files, git refs, statuses).
2. Apply software HAZOP guide words to each step/handoff: `NO` (missing/skipped), `MORE/LESS` (truncation/scale), `PART OF` (partial write), `REVERSE/OTHER THAN` (wrong branch/format/exit), `BEFORE/AFTER/LATE` (stale status after push, race).
3. Keep only deviations physically reachable in the target runtime or CI environment.
4. Trace current behavior (`file:line`) for each reachable deviation to determine whether it fails closed or fails open/silently.
5. Require a guard or test for every reachable deviation that fails open or leaves partial state.

## Evidence

Compact `Step | Guide word | Reachable deviation | Behavior (fail-closed/open) | Mitigation` table.

## Failure signal

Any reachable deviation that silently passes (exit 0 on error), leaves partial state, or fails open on a gate.
