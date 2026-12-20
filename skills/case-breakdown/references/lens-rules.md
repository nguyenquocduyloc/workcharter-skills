# Lens: rules

Load only when triggered in [selection](selection.md). Record blocker/major cases per [cases](cases.md).
Triggers: [rule-consistency-audit](method-rule-consistency-audit.md), [decision-table-bva](method-decision-table-bva.md), [scenario-tracing](method-scenario-tracing.md), [mutation](method-mutation.md).

## Plan-time cases

- `rules.conflicts`: overlapping rules, precedence ties, missing/fallback fail-closed outcomes, interacting pairs, overrides without a precedence link.
- `rules.boundaries`: zero/one/empty/whitespace/missing inputs, min/max/`N-1`/`N`/`N+1`, duplicates, 10x/100x scale, `<` vs `<=`, rounding, overflow.
- `rules.checker`: threat assumptions on malformed/out-of-order inputs, false-accept and false-reject modes, derived behavior vs self-reported flags, unmasked exit codes.

## Builder self-check

- Map every threshold, conditional, and precedence rule to explicit boundary values and negated cases.
- Verify no new or edited rule contradicts an existing standing rule across consumers.

## Reviewer verification

- Trace concrete boundary and conflict scenarios through the changed rules and verify fail-closed defaults.
- Check checkers and validators against adversarial/malformed inputs and masked exit codes.

## Mechanical checks

- Run [decision-table-bva](method-decision-table-bva.md) on thresholds/conditionals and [rule-consistency-audit](method-rule-consistency-audit.md) on normative text.
- Run [scenario-tracing](method-scenario-tracing.md) on rule text and [mutation](method-mutation.md) when triggered per [selection](selection.md).
