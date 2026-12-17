---
name: case-breakdown
description: Breaks a plan into material cases, maps each to an enforcing rule and independent check, and flags coverage gaps before Confirm. Use when planning or stress-testing a consequential change.
---
# Case breakdown

List every material case a change must handle before Confirm, map each to what enforces and checks it, and flag unmapped gaps early.

1. Open [selection](references/selection.md) and sweep every pack's observable trigger against the change under its selection rules to decide which packs to load.
2. Open [cases](references/cases.md) for the case table contract, risk levels, statuses, coverage bar, keyed notes, freeze rules, split gate and measurement.
3. Investigate all five core areas and every triggered pack (loading only those `references/pack-*.md` files), following the seams in [selection](references/selection.md).
4. Enter only blocker or major cases into the table using the contract and statuses in [cases](references/cases.md).
5. Record one disposition line per pack above the case table and end the pass with the cross-pack interaction check, both as specified in [selection](references/selection.md).
6. Check the split exit gate at Confirm and freeze the table; after Confirm, handle new cases only as [cases](references/cases.md) allows.

## Verify

- Every pack has a disposition line above the table and the cross-pack interaction check from [selection](references/selection.md) is recorded.
- Every row meets the table format, risk coverage bar, swap test and keyed-note rules in [cases](references/cases.md).
- Every row marked covered meets the source-verification rule in [cases](references/cases.md).

## Stop and ask

- A row triggers a blocking status or exceeds the split gate in [cases](references/cases.md).
- A proposed exclusion conflicts with the exclusion rule in [cases](references/cases.md).
