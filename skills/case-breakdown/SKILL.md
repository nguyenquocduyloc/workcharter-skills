---
name: case-breakdown
description: Canonical lens and method catalog plus case table for planning, build, and review. Use before Confirm or to load lenses.
---
# Case breakdown

Canonical catalog of lenses and trigger-gated methods for planning, builder self-review, and independent review.

## Planning (before Confirm)

1. Open [selection](references/selection.md) and sweep every lens's observable trigger once before investigating to decide which lenses and methods to load.
2. Open [cases](references/cases.md) for the case table contract, risk levels, statuses, coverage bar, keyed notes, freeze rules, split gate, and measurement.
3. Investigate all five core areas and every triggered or owner-added lens unless already removed prospectively by owner risk acceptance per [selection](references/selection.md) (loading only those remaining `references/lens-*.md` files and the `references/method-*.md` files they trigger), following the seams in [selection](references/selection.md).
4. Enter only blocker or major cases into the table using the contract and statuses in [cases](references/cases.md).
5. Record one disposition line per lens above the case table and end the run with the cross-lens interaction check, both in [selection](references/selection.md).
6. If the owner adds a lens or removes a triggered lens at Confirm, apply any added lens and reconcile any removed disposition and cross-lens interaction check before freezing (keeping already-discovered cases and all blocking and split exit gates) per [selection](references/selection.md); then check the split exit gate at Confirm and freeze the table; after Confirm, handle new cases only as [cases](references/cases.md) allows.

## Build self-review and review

1. Sweep [selection](references/selection.md) once against the diff before your passes without opening any lens or method file just to test applicability.
2. Load only the triggered and owner-added `references/lens-*.md` files not removed per [selection](references/selection.md) and the `references/method-*.md` files they trigger, skipping and recording any removed lens and recording any owner-added lens per [selection](references/selection.md), and running the caller's sections (`## Builder self-check` or `## Reviewer verification`, plus `## Mechanical checks`).

## Verify

- Every lens has a disposition line above any case table and the cross-lens interaction check from [selection](references/selection.md) is recorded.
- Every case row meets the table format, risk coverage bar, swap test, and keyed-note rules in [cases](references/cases.md).
- Every row marked covered meets the source-verification rule in [cases](references/cases.md).

## Stop and ask

- A row triggers a blocking status or exceeds the split gate in [cases](references/cases.md).
- A proposed exclusion conflicts with the exclusion rule in [cases](references/cases.md).
