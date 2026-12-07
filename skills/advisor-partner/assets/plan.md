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

The advisor plan records what the user confirmed. It is not an item's `plan.md` (the orchestrator's plan for that item). Status `draft` is not a grant: nobody builds from it; set `confirmed` when the user accepts the Confirm statement and `done` when the work is delivered (in Explain, the confirmed objective and the delivered Critique). User answers are word for word: a summary is not their words. Never copy a secret or private personal data: keep the decision-bearing part and mark `[omitted: <kind>]` (`agents/protocols/escalation.md`, "Recording an answer"). File: `work/plans/<YYYY-MM-DD>-<slug>.md`.

## Objective
<The user's words, quoted.>

## Outcome picture
The user's answers to the two open outcome questions, recorded verbatim.
Purpose: <what they will use it for, and what tells them it succeeded>
Picture: <what the finished result looks like>

## Clarifications
| Id | Question | User's answer (verbatim) |
|---|---|---|
| <A1> | <question and its readings a), b), c)> | <the user's words> |

## Terms
Settled terms to carry to the orchestrator, who owns the glossary. One row per term; meanings only, no implementation detail.
| Term | Meaning | Source answer id |
|---|---|---|
| <canonical term> | <what it means in this project> | <A1> |

## Decisions
| Id | Question | Choice | Rejected (why) | Reasons | Lens | Confidence | Consequence |
|---|---|---|---|---|---|---|---|
| <B1> | <question> | <the user's choice> | <the options not chosen, and why> | <why> | <Evaluation Lens in one line> | <high, medium or low, and what would settle it> | <what it commits the project to> |

## Advisor-decided
Choices the advisor made because they failed the owner-decision filter; the user may veto any at Confirm.
- <choice and reason>

## Sources
The entities every recommendation rests on: source and version each covers.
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
The user's choices from the Confirm statement's last section: mode, way, models, merge.
- <choice>

## Resume
Point to files, never copy; no secrets; mark any omission `[omitted: <kind>]`.
- Phase and round: <phase, round n>
- Topic letters used: <A, B>
- Open questions: <id, date asked, wording; or "none">
- Next question or step: <what comes next>
- In flight: <pointers only: pull requests, branches, agents, briefs>
- If/then: <if the user answers X, then do Y>

## Todo
- [ ] <task> (<item id or pull request link>)

## UNCONFIRMED points
- <point, its evidence and who must confirm it; or "none">

## Risks accepted and disagreements
Each risk the user accepted, or verdict they overrode, in their words.
| Id | Risk or disagreement | The user's words (verbatim) |
|---|---|---|
| <R1> | <the named risk or the disagreement> | <the user's words, or `[omitted: <kind>]`> |
