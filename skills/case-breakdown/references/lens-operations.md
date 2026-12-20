# Lens: operations — Performance and operations

Load only when triggered in [selection](selection.md). Respect the `engineering` vs `operations` seam. Record cases per [cases](cases.md).
Triggers: [hazop-deviation](method-hazop-deviation.md), [fault-injection-io](method-fault-injection-io.md), [premortem-plan](method-premortem-plan.md), [pairwise](method-pairwise.md).

## Plan-time cases

- `operations.dependencies`: external tool/service/upstream failures, context/time/quota shortfalls with explicit stops, packaging/flat-layout constraints.
- `operations.timing`: out-of-order/replay/concurrent execution, TOCTOU/stale head after push, append-and-report after freeze.
- `operations.performance`: latency, startup context bytes, CI/test runtime, token/memory/resource growth under scale.
- `operations.transition`: backward compatibility for existing consumers, generated projects, indexes, and upgrades.
- `operations.irreversibility`: undoable side effects, explicit pause/rollback/exit gates; `operations.recovery`: fast drift/partial-write detection and audit trail.

## Builder self-check

- Measure runtime, startup/context bytes, and generated-project sync/check outputs; confirm no silent degradation or masked exit codes.
- Verify upgrade/transition paths and error recovery leave no partial or corrupt state.

## Reviewer verification

- Inspect multi-step scripts/workflows for race conditions, stale-state hazards, performance regressions, and unguarded irreversible steps.
- Verify compatibility with existing consumers and optional module cuts.

## Mechanical checks

- Run [hazop-deviation](method-hazop-deviation.md) on multi-step pipelines/workflows and [fault-injection-io](method-fault-injection-io.md) on scripts/subprocesses.
- Run [premortem-plan](method-premortem-plan.md) before non-trivial rollouts and [pairwise](method-pairwise.md) when CI/template matrix options change.
