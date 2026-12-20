# Lens: evidence — Evidence and origin

Load only when triggered in [selection](selection.md). Respect the `assumptions` vs `evidence` seam. Record cases per [cases](cases.md).
Triggers: [traceability-matrix](method-traceability-matrix.md), [refute-or-promote](method-refute-or-promote.md), [metamorphic-testing](method-metamorphic-testing.md).

## Plan-time cases

- `evidence.claims`: load-bearing factual claims cite current primary sources (with preprint status/ids where applicable); scoped without silent extrapolation; paths/symbols/outputs rechecked against source; inferences labeled.
- `evidence.quality`: incomplete/stale/duplicated/truncated/backfilled inputs, lineage preservation, authoritative reconciliation, end-state checks without exit-masked pipes.
- `evidence.bias`: sampling/selection/survivorship bias, explicit uncertainty bounds and confidence levels, sensitivity to shifted baselines.
- `evidence.metrics`: proxy divergence, targets treated as quotas inducing padding/merging, score gaming, paired leading/lagging checks.

## Builder self-check

- Recheck every cited file path, symbol name, line count, byte measurement, and command output directly against the current committed head.
- Map every requirement/decision to its enforcing file and verifying check before handing over.

## Reviewer verification

- Trace every factual claim, source citation, and numeric report back to primary source and run commands yourself rather than trusting pasted output.
- Verify no requirement or confirmed decision was silently dropped or narrowed across the diff.

## Mechanical checks

- Build [traceability-matrix](method-traceability-matrix.md) when implementing multi-requirement plans or ADRs.
- Run [refute-or-promote](method-refute-or-promote.md) on every candidate blocker/major finding before reporting, and [metamorphic-testing](method-metamorphic-testing.md) on heuristic/eval metrics.
