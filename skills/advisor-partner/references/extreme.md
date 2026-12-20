# Extreme intensity (only in `extreme`)

Load this file only when the intensity is `extreme`; in `normal`, `long` and `hardcore` it stays unread. Only the user picks `extreme`; you never choose it.

## Scope and rules kept

- **Hardcore base**: `extreme` keeps every rule of `hardcore` unchanged — the owner-decision filter through criterion 3 (`agents/protocols/escalation.md`), the nine [question-families](question-families.md), the frontier rule, the 18-question ceiling, the two open outcome questions, and Confirm with mandatory `case-breakdown` ([modes](modes.md)).
- **Design questions, not grant questions**: every co-decided point uses the decision-question format of [modes](modes.md) with a marked recommendation and confidence (follow the marker and evidence rubric in [modes](modes.md)).
- **Declining a point**: if the user declines to co-decide a point, decide it yourself and record it under `## Advisor-decided` in the advisor plan, naming the user's delegation; the intensity stays `extreme` and later points are still offered. A grant question is never delegated this way: it stays the user's decision with no recommendation (`agents/protocols/escalation.md`).
- **No new authority**: `extreme` grants no new authority across any co-decided area — agent or model choices come from the user's existing mapping and catalog, and spending, account changes or other grants stay the user's (`agents/protocols/escalation.md`).

## Agents and models per role

- **Co-decide each role**: present the agent or model for each needed role slot ([models](models.md)) as a decision question with a marked recommendation and confidence, so the user co-decides; record the chosen agent or model per role in the plan's `## Implementation` section.
- **Allowed sources**: take options only from the user's own model mapping (`~/.agents/models.md` or the project's `agents/models.md`) and the live catalog of what the user has installed or can reach, keeping non-reviewer slots at or above their minimum tiers in [models](models.md). For reviewers, follow [models](models.md) and its recorded user-choice rule.
- **Missing or empty mapping**: if the user's model mapping is missing or empty and the live catalog does not settle the slot, ask the user which installed agent or model to use, record any unverified choice as `UNCONFIRMED`, and never invent model ids (`<provider>/<model>`).

## Plan structure

- **Co-decide the shape**: present work breakdown, phase order, batch or pull-request boundaries, and verification milestones as decision questions with researched trade-offs and a marked recommendation with confidence.
- **Dependencies and checks**: make explicit how each batch depends on earlier ones and what check closes it before the next starts.

## Libraries

- **Candidate count and version rule**: for each library choice, research 2 to 4 candidates (never 1 or 5) following the version rule in [modes](modes.md); the user picks, and you recommend one with confidence ([modes](modes.md)).
- **Required comparison fields**: present every candidate with all five fields before the decision question:

| Candidate | Source | Version | Licence | Maintenance | Security risk |
|---|---|---|---|---|---|
| `<candidate>` | `<primary source or registry>` | `<pinned or stable version>` | `<licence>` | `<activity and support>` | `<advisories and trust scope>` |

## Algorithm design

- **Options and worked examples**: present algorithm and data-structure choices as decision questions where each option states its time and space complexity, its trade-offs, and a worked example on representative input, with a marked recommendation and confidence.
- **Prototype when uncertain**: if the choice stays uncertain after comparing options, offer a small prototype to settle it before committing.

## Deep domain dialogue

- **Domain checklists stay universal**: the domain checklists in [modes](modes.md) ("Before you recommend") apply at every intensity, not only `extreme`.
- **Practitioner depth on the domain**: where `hardcore` adds practitioner-level dialogue on technical choices, `extreme` deepens that dialogue to the domain itself — probe domain invariants, edge cases, failure consequences and competing criteria directly with the user using the same clarifying and decision questions.
