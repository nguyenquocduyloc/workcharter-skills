# Method: rule-consistency-audit

**Trigger:** A change edits an agent instruction file, skill, ADR, workflow policy, or template rule text.

## Procedure

1. Extract every normative rule touched or referenced as a tuple: `(id, authority_level, scope, trigger, obligation_or_prohibition)`.
2. Gather existing active rules in the same authority scope from the trusted default branch and the current diff.
3. Compare every pair of rules with overlapping scope or triggers for direct contradiction (`must` vs `must not`) or unresolved precedence.
4. Check for unreachable/vacuous rules (a higher-precedence rule blocks every trigger) and silent gaps (valid cases matching no rule).
5. For any suspected conflict, build a concrete 2-line input scenario that simultaneously triggers both rules and check whether a compliant action exists.
6. Compare changed rules that ship into generated projects with each root rules file the template's options can generate. Record contradictions with the corresponding options.
7. Report only conflicts backed by a concrete triggering scenario and exact file/line citations.

## Evidence

Extracted rule table and conflict/gap list with concrete triggering scenarios and file/line citations.

## Failure signal

Any pair of same-authority rules with no mutually compliant action on a valid scenario, an undefined precedence tie, or an unreachable rule.
