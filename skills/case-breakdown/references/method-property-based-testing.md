# Method: property-based-testing

**Trigger:** A change adds or modifies pure or deterministic code logic (parsers, classifiers, path matchers, normalizers, serializers, stateful transforms). For docs-only changes or projects without a test suite, property-based testing is not loaded, so it can never block one.

## Procedure

1. Read the specification or docstring (not only the implementation) and state 2–4 universal properties (idempotence, monotonicity, round-trip, valid domain, order invariance).
2. Write targeted property strategies covering realistic and edge inputs rather than overly broad noise that misses key branches.
3. Run the property suite with a deterministic seed and at least 100 examples per property, keeping runtime bounded.
4. Inspect any minimized counterexample to confirm whether it exposes a real defect or an overly strong property.
5. Verify properties fail against a mutated or base implementation in a disposable copy; builders retain high-signal property tests in the suite, while reviewers remain read-only and report any falsifying counterexample as a regression case without editing tracked files.

## Evidence

Property test definitions, example counts, and any minimized counterexample observed.

## Failure signal

Any falsifying example violating a documented invariant, or properties that trivially mirror the implementation formula.
