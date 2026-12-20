# Lens: tests — Tests and oracles

Load only when triggered in [selection](selection.md). Record blocker/major cases per [cases](cases.md).
Triggers: [fail-on-base](method-fail-on-base.md), [mutation](method-mutation.md), [property-based-testing](method-property-based-testing.md), [metamorphic-testing](method-metamorphic-testing.md), [adversarial-inputs](method-adversarial-inputs.md), [diff-base-vs-head](method-diff-base-vs-head.md).

## Plan-time cases

- `tests.oracles`: assertions test real invariants rather than tautologies, mocked results, or vacuous absence checks; non-deterministic checks define explicit tolerances.
- `tests.base`: new or changed tests actually fail on the base commit and pair positive cases with negative or mutated-rule assertions.
- `tests.graders`: fixtures/sandboxes clean up, never mutate host state, and test graders/parsers against adversarial and order-permuted inputs.

## Builder self-check

- Run new/changed tests on the base commit via [fail-on-base](method-fail-on-base.md) and confirm they fail for the right reason.
- Apply [mutation](method-mutation.md) when triggered.

## Reviewer verification

- Re-run tests yourself; confirm new tests fail on base and assertions test derived behavior rather than implementation formulas.
- Check fixtures, graders, and parsers for vacuous passes, missing negative cases, and destructive side effects.

## Mechanical checks

- Run [fail-on-base](method-fail-on-base.md) on changed code/tests. Run [mutation](method-mutation.md) on those changes (not loaded for docs-only changes or projects without a test suite, per [selection](selection.md)).
- Trigger [property-based-testing](method-property-based-testing.md) on deterministic logic, [metamorphic-testing](method-metamorphic-testing.md) on oracle-free graders/prompts, [adversarial-inputs](method-adversarial-inputs.md) on graders, parsers, validators, and path matchers, and [diff-base-vs-head](method-diff-base-vs-head.md) on refactors.
- For each added or changed fixture, example, or evaluation case with an expected verdict, check that verdict against the documented rules it exercises. Check lifecycle and record-keeping rules for each path the case exercises.
