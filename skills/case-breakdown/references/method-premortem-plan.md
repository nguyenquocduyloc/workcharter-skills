# Method: premortem-plan

**Trigger:** Planning phase for a non-trivial change (multiple modules, new pipeline stage, new ADR, or sensitive paths/CI).

## Procedure

1. Assume the change merged two weeks ago and caused a concrete failure (broken CI, silent gate bypass, runaway loop, or broken generated project).
2. Write 5–7 specific failure stories starting from how it broke, covering edge inputs, interactions with standing rules, agent failure modes, and template upgrades.
3. Reject vague risks; require each story to name a concrete component, trigger condition, and observable symptom.
4. For the top 3–5 highest-impact stories, add an explicit design mitigation or acceptance test to the plan before building.
5. Carry those mitigations into the plan's case table or traceability checks for review.

## Evidence

Ranked list of concrete failure stories mapped to pre-build mitigations or test cases.

## Failure signal

High-impact failure stories left in the plan with no guard, fallback, or planned verification check.
