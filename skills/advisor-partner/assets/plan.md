---
format: 1
title: <objective>
status: draft
mode: advise
skill: advisor-associate
intensity: normal
---

## Resume
- Phase and round: <phase, round>
- Topic letters used: <letters>
- Next question or step: <next action>
- Blocker: <open question id or none>
- If/then: <next branch>

## Objective and outcome
Purpose and finished-result picture. Record both outcome answers in the plan's `Answers` section. Include scope, non-goals, success criteria and UNCONFIRMED points.

## Terms
Settled terms to carry to the orchestrator, who owns the glossary. One row per term; meanings only, no implementation detail.

| Term | Meaning | Source answer id |
|---|---|---|

## Decisions
<!-- One line each: - D1 <question and choice> — Rejected (why), Reasons, Lens, Confidence, Consequence. -->

## Advisor-decided
<!-- One line each: - D2 <choice and reason, including any delegation>. Use the same decision id sequence. List these for veto at Confirm. -->

## Answers
<!-- Use the stdin recorder. Cite answer ids for risks and acceptance. -->

## Open questions
<!-- One line each: - Q1 <question>. -->

## Todo
<!-- Weights sum to 100 in every status. Use provisional weights in draft, then set them at Confirm. A line counts toward completion only with evidence (optional integration: `progress-report`). -->
- [ ] 100% T1 <deliver or verify the outcome> — evidence: pending

## In flight
<!-- One line per PR: - PR1 <pointer and status>. -->

## Cases and evidence
Material cases or declined offer, sources with dates and versions, accepted risks and dates. Cite answer ids for the user's words. At hardcore and extreme record candidate methods, baseline and comparative checks, results and Method Confirm picks. At extreme add the blueprint and adversarial stress-test result.

## Implementation
Brief or Implement only.
- Deliverable and checks: <scope and review>
- Agent or model per role: <slot and confirmed assignment>
- Review-round backstop: <from the quality-level decision table>
- By delivery item: <kill criterion, fallback and evidence that triggers it>
- Quality: <prototype, usable, solid (or "default, not chosen"), polished>; deadline: <YYYY-MM-DD or "no deadline">
- Parallelism level: <confirmed level and whether per-lens reviews run in parallel>
- Lenses: <confirmed lens slugs>
- Added lenses: <lens slugs explicitly added at Confirm, or none>

## Accepted defects
Use the quality-level decision table linked from delivery guidance.

| What | Severity | Why accepted | Workaround | Paydown |
|---|---|---|---|---|
