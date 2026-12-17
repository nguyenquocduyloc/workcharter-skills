# Pack: evidence

Load this pack only when its trigger in [selection](selection.md) fires. Respect the `assumptions` vs `evidence` seam in [selection](selection.md) so concerns do not duplicate. Record material cases as defined in [cases](cases.md).

## `evidence.claims` — Claims and support

- Does every load-bearing factual claim cite a primary, current source (with date and version where applicable) rather than memory or secondary summary?
- Are claims scoped accurately — no silent extrapolation from one sample, version or environment to all cases?
- Have all cited URLs, file paths, symbol names and observed outputs been rechecked directly against the current source?
- Are unverified points and inferences labelled explicitly rather than presented as settled facts?

## `evidence.quality` — Data quality, provenance and reconciliation

- Could inputs be incomplete, stale, duplicated, truncated or transformed without preserving lineage?
- When two sources or counts disagree, how are they reconciled, and which source is authoritative?
- Does a check verify the actual end state rather than relying on a summary count or exit-masked pipeline?
- What happens when upstream data is delayed, backfilled or schema-drifted?

## `evidence.bias` — Bias and uncertainty

- Could sampling, survivorship or selection bias skew the observed result or hide failing populations?
- Are uncertainty bounds, assumptions, unverified inferences and confidence levels stated plainly instead of hidden behind false precision?
- How sensitive is the conclusion if a key input or baseline shifts?

## `evidence.metrics` — Metrics and gaming

- Can a metric or target be satisfied while the underlying purpose fails (proxy divergence)?
- Would treating a target signal as a quota induce padding, merging or hiding real cases?
- Can an actor game the score, threshold or check without solving the underlying problem?
- Are leading and lagging checks paired so short-term wins cannot hide long-term regression?
