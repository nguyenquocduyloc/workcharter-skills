---
title: <short title of the objective>
status: draft
mode: <advise|brief|implement|explain>
intensity: <normal|long|hardcore|extreme>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
items: []
---
# Advisor plan: <short title>

This plan is not an item's `plan.md`. Status `draft` is not a grant: nobody builds from it; set `confirmed` when the user accepts the Confirm statement and `done` when the work is delivered (in Explain, the confirmed objective and the delivered Critique). User answers are word for word: a summary is not their words. Never copy a secret or private personal data: keep the decision-bearing part and mark `[omitted: <kind>]` (`agents/protocols/escalation.md`, "Recording an answer").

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
Choices the advisor made because they failed the owner-decision filter, or points the user declined to co-decide and delegated at `extreme` (naming the user's delegation); the user may veto any at Confirm.
- <choice and reason>

## Sources
| Entity | Source | Date | Version |
|---|---|---|---|
| <library, tool, standard, product or named idea> | <link or file> | <YYYY-MM-DD> | <version the source covers> |

## Scope
- <what the work covers>

## Non-goals
- <what it does not cover>

## Success criteria
1. <criterion>. Check: `<command>`. Expected: <result>.

## Cases
Not required at `normal`; at `long`, offer `case-breakdown` when the change has a `high`-risk trigger in `agents/skills/case-breakdown/references/cases.md` (the user may decline; record a declined `long` offer here); mandatory at every intensity above `long` before Confirm; whenever it runs and the skill is not installed, list material cases here by hand; follow `agents/skills/case-breakdown/references/selection.md` and record the table defined in `agents/skills/case-breakdown/references/cases.md`.

## Implementation
- <choice>
- Agent or model per role: <slot>: <agent or model (tier); or UNCONFIRMED>
- PR round budget: <confirmed value or fix-loop default>
- Per-thread cap: <fixed value from the fix-loop rule>
- Quality: <prototype | usable | solid (or "default, not chosen") | polished>; deadline: <YYYY-MM-DD or "no deadline">
- Parallelism level: <confirmed level and whether per-lens reviews run in parallel>
- Lenses: <confirmed lens slugs>
- Added lenses: <lens slugs explicitly added at Confirm, or none>

## Lens removals

Record each removal under the rule in `agents/skills/case-breakdown/references/selection.md`. Write `none` when there are no removals.

| Lens | Risk accepted | Date |
|---|---|---|
| <lens slug> | <accepted risk> | <YYYY-MM-DD> |

## Resume
Point to files, never copy; no secrets; mark any omission `[omitted: <kind>]`.
- Phase and round: <phase, round n>
- Topic letters used: <A, B>
- Open questions: <id, date asked, wording; or "none">
- Next question or step: <what comes next>
- In flight: <pointers only: pull requests, branches, agents, briefs>
- If/then: <if the user answers X, then do Y>

## Todo
Weights sum to 100, set at Confirm, and a line counts toward completion only with evidence; the `progress-report` skill reads this section.
- [ ] <weight>% <task> (<item id or pull request link>) — evidence: <merged pull request with green CI, or delivered file>

## UNCONFIRMED points
- <point, its evidence and who must confirm it; or "none">

## Risks accepted and disagreements
Each risk the user accepted, or verdict they overrode, in their words.
| Id | Risk or disagreement | The user's words (verbatim) |
|---|---|---|
| <R1> | <the named risk or the disagreement> | <the user's words, or `[omitted: <kind>]`> |

## Accepted defects
Red lines and the review and CI gates are never waived at any quality level.
| What | Severity | Why accepted | Workaround | Paydown |
|---|---|---|---|---|
| <what the defect is> | <severity> | <why it is accepted> | <workaround or none> | <when or how it will be fixed> |
