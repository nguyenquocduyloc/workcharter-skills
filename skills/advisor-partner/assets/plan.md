---
title: <short title of the objective>
status: draft
mode: <advise|brief|implement|explain>
intensity: <normal|long>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
items: []
---
# Advisor plan: <short title>

The advisor plan is the advisor's record of what the owner confirmed. It is not an item's `plan.md` (the orchestrator's plan for that item). Status `draft` is not a grant: nobody builds from it. Set `confirmed` when the owner accepts the Confirm statement (in Explain, when they confirm the restated objective) and `done` when the confirmed work is delivered (in Explain, when the Critique is delivered). Write owner answers word for word: a summary is not the owner's words. Never copy a secret or private personal data: quote the decision-bearing part and mark `[omitted: <kind>]` (`agents/protocols/escalation.md`, "Recording an answer"). File: `work/plans/<YYYY-MM-DD>-<slug>.md`.

## Objective
<The owner's words, quoted.>

## Outcome picture
The owner's answers to the two open outcome questions, recorded verbatim.
Purpose: <what they will use it for, and what tells them it succeeded>
Picture: <what the finished result looks like>

## Clarifications
| Id | Question | Owner's answer (verbatim) |
|---|---|---|
| <A1> | <question and its readings a), b), c)> | <the owner's words> |

## Decisions
| Id | Question | Choice | Reasons | Lens | Confidence | Consequence |
|---|---|---|---|---|---|---|
| <B1> | <question> | <the owner's choice> | <why> | <Evaluation Lens in one line> | <high, medium or low, and what would settle it> | <what it commits the project to> |

## Advisor-decided
Choices the advisor made itself because they failed the owner-decision filter. The owner may veto any of them at Confirm.
- <choice and reason>

## Sources
The entities every recommendation rests on, each with the source that grounds it and the version that source covers.
| Entity | Source | Date | Version |
|---|---|---|---|
| <library, tool, standard, product or named idea> | <link or file> | <YYYY-MM-DD> | <version the source covers> |

## Scope
- <what the work covers>

## Non-goals
- <what it does not cover>

## Success criteria
1. <criterion>. Check: `<command>`. Expected: <result>.

## Implementation
The owner's choices from the last section of the Confirm statement: the mode after Confirm, which of the three ways runs the work, the models, the merge.
- <choice>

## Todo
- [ ] <task> (<item id or pull request link>)

## UNCONFIRMED points
- <point, the evidence behind it, and who must confirm it; or "none">

## Risks accepted and disagreements
Each named risk the owner accepted, or each verdict the owner overrode, in the owner's words verbatim.
| Id | Risk or disagreement | The owner's words (verbatim) |
|---|---|---|
| <R1> | <the named risk or the disagreement> | <the owner's words, or `[omitted: <kind>]`> |
