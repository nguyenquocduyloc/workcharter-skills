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
For whom, what bothers them now, how success shows, and the picture. Record the outcome answers in the plan's `Answers` section. Include scope, non-goals, success criteria and UNCONFIRMED points.

## Terms
Settled terms for the orchestrator, who owns the glossary: one row each, meanings only, no implementation detail.

| Term | Meaning | Source answer id |
|---|---|---|

## Decisions
<!-- One line each: - D1 <question and choice> — Rejected (why), Reasons, Lens, Confidence, Consequence. -->

## Advisor-decided
<!-- One line each: - D2 <choice and reason, including any delegation> — touches: nothing — shown: <box 3 item 2, question Q7, message 4 or final report; until then not yet>. Use the same decision id sequence. Show each for veto. -->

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
<!-- One line per investigation: - Research: <question> — source: <opened, version or date> — changed: <what>; or — skipped: internal, covered or unreachable. -->
<!-- Brief and Implement: - Fresh reader: <model, each finding and what became of it, or why none ran>. -->
Material cases or declined offer, sources with dates and versions, accepted risks and dates. Cite answer ids for the user's words. State how an outside tool behaves only with the source or run that shows it, otherwise as UNCONFIRMED, also after the user's yes. At hardcore and extreme record candidate methods, baseline and comparative checks, results and Method Confirm picks. At extreme add the blueprint and adversarial stress-test result.

## Implementation
Brief or Implement only.
- Workflow: <one agent builds, another reviews, the builder fixes what it finds; or none>
- Deliverable and checks: <scope and review>
- Delivery way: <way, reason, any orchestrator>
- Builder: <model and effort or, never in Brief, "this session">
- Reviewer: <model and effort, or none>
- Independent reviews: <number per item>
- Review-round backstop: <from the quality-level decision table>
- By delivery item: <kill criterion, fallback and evidence that triggers it>
- Quality: <level, or "default, not chosen">; deadline: <YYYY-MM-DD or "no deadline">
- Where to look: <official sources; this computer only; or the open web, official sources first>
- Faults the user judges: <those agreed, or none>
- Parallelism level: <confirmed level and whether per-lens reviews run in parallel>
- Lenses: <confirmed lens slugs>
- Added lenses: <lens slugs explicitly added at Confirm, or none>

## Accepted defects
Use the quality-level decision table.

| What | Severity | Why accepted | Workaround | Paydown |
|---|---|---|---|---|
