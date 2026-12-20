# Method: decision-table-bva

**Trigger:** A change adds or edits branching policy rules, tier/threshold logic, numeric/size cutoffs, or conditional clauses in code or rule text.

## Procedure

1. List every input condition, predicate, and numeric threshold in the diff (code or rule text).
2. Build a compact decision table covering all condition combinations and record each cell's required outcome.
3. For every numeric or size boundary `B`, enumerate `B - 1`, `B`, `B + 1`, zero, empty, and malformed inputs.
4. For natural-language conditionals ("if A then B"), verify whether A is sufficient only or also necessary (check what holds when `not A`).
5. Map each table row and boundary value to a unit test (for code) or an explicit clause/example (for rule text).
6. Run the boundary tests or verify every decision-table cell resolves to one unambiguous outcome.

## Evidence

Decision table with condition/outcome cells, boundary value list, and mapped test names or rule clauses.

## Failure signal

Any empty or unassigned cell, two rows matching the same input with different outcomes, an untested `B - 1`/`B`/`B + 1` boundary, or an unspecified fallback.
