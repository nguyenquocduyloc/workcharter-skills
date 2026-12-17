# Case selection and disposition

Read this file alone to decide which packs apply. Never open a pack file just to learn whether it applies. **Split** is an exit gate checked at Confirm, not a row area. For the row contract, statuses, risk, coverage, keyed notes, freeze rules, split gate and measurement, see [cases](cases.md).

## Core areas (investigated every pass)

Every area keeps a stable slug for measurement:

- `fidelity`: decisions, non-goals, unsupported additions, silent narrowing or widening.
- `outcome`: could every rule be met while the result fails its purpose, and how would we know.
- `people`: who acts, receives, depends on or bears the result, and the worst plausible loss.
- `assumptions`: completeness, feasibility, load-bearing assumptions.
- `consistency`: the same rule, figure or term in several places, versions or consumers, plus a deterministic search for retired terms when a term or rule changed.

## Core and pack seams

Give each seam one line so it does not produce duplicate rows:

- `assumptions` vs `evidence`: `assumptions` checks what the plan takes for granted (completeness, feasibility, load-bearing premises); `evidence` checks the support, provenance, quality, bias and gameability of claims, data and metrics.
- `people` vs `trust`: `people` identifies who acts, receives, depends on or bears the worst plausible loss; `trust` checks authority, identity, consent, misuse or untrusted input, privacy or secrets, and legal, contractual, licensing or ethical obligations.

## Pack trigger index

Every pass sweeps every pack's observable trigger against the change, never by project label. There is no cap on packs (never impose a 2-pack cap), and an applicable pack is never skipped for budget. Load only the pack files whose trigger fires:

- `rules` ([pack-rules](pack-rules.md)): triggers when the change adds or modifies rules, precedence, interacting pairs, thresholds, limits or counts, boundaries, state machines, or any checker, rubric or validator.
- `trust` ([pack-trust](pack-trust.md)): triggers when the change touches identity, authority or delegation, consent, untrusted input or misuse/injection surfaces, secrets, privacy or confidential material, or legal, contractual, licensing or ethical obligations.
- `evidence` ([pack-evidence](pack-evidence.md)): triggers when the change makes factual claims, relies on measurements, metrics, scores or data pipelines, requires provenance or reconciliation, or defines targets that could be gamed.
- `use` ([pack-use](pack-use.md)): triggers when the change produces human-facing artifacts, docs, messages, workflows or interfaces, or affects comprehension, accessibility or exclusion (including people affected who never interact with the result).
- `operations` ([pack-operations](pack-operations.md)): triggers when the change depends on external services, tools, people or quotas, involves timing, ordering, concurrency or staleness, changes compatibility with existing consumers, includes irreversible steps, or needs detection, audit trails or recovery.

## Disposition record and interaction check

Record one line per pack above the case table using one of three dispositions:

- `selected (<CB-xx>, ...)`: naming the case IDs it produced.
- `examined, no material case`: trigger fired and the pack was read, with no blocker or major case found.
- `not applicable — <absent trigger>`: naming the observable trigger that is absent.

End every pass with one cross-pack interaction check on the most consequential outcome: when two or more packs are selected, combine two selected packs (the pair most likely to produce the most consequential outcome); when a single pack is selected, combine it with a core area; when none is selected, record that no pack was selected.
