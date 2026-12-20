# Lens: engineering — Engineering and maintainability

Load only when triggered in [selection](selection.md). Respect the `engineering` vs `operations` seam. Record cases per [cases](cases.md).
Triggers: [diff-base-vs-head](method-diff-base-vs-head.md), [premortem-plan](method-premortem-plan.md), [pairwise](method-pairwise.md), [property-based-testing](method-property-based-testing.md).

## Plan-time cases

- `engineering.structure`: single source of truth without duplicate logic or split contracts; clean module boundaries, shallow nesting, and ease of future change.
- `engineering.dx`: developer experience — commands are easy to set up, run locally, and debug, with actionable error messages and low ceremony.

## Builder self-check

- Check the diff for duplicated helpers, dead branches, hidden coupling, or overly complex abstractions; extract shared helpers locally.
- Verify setup, CLI flags, error messages, and local test commands work smoothly from a clean tree.

## Reviewer verification

- Verify no logic is duplicated across modules/skills, boundaries stay clear, and future changes can swap or extend parts cleanly.
- Check developer workflows (help output, error clarity, local test execution) for unnecessary friction.

## Mechanical checks

- Run [diff-base-vs-head](method-diff-base-vs-head.md) on refactors/templates to verify untouched paths behave identically.
- Run [premortem-plan](method-premortem-plan.md) at planning time, [pairwise](method-pairwise.md) when multi-option config/template questions change, and [property-based-testing](method-property-based-testing.md) on pure logic.
