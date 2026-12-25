# Splitting work into pull requests and waves

Read this reference on demand when planning a brief across pull requests or contributors: by the orchestrator at step 2 of `orchestrate-work` (`SKILL.md`), in the cases that step names, and by the advisor before Confirm. Without pull requests, read them as your place file says. Where nothing merges during the run, the place file's line on units that depend on each other goes before the waves here, unless the project's own `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) asks for a sequence.

- Inter-role delivery boundaries, vertical wave order, integrating-builder scoping, single-home rule authoring, and the generated-output exception are governed by `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) ("Delivery shape and boundaries", "What can run in parallel", and "What must not").
- Quota limits, concurrency caps and the stop threshold are governed by `SKILL.md` step 2 ("Plan"), and strict-reviewer handling by `references/request-review.md` ("Who reviews"); apply them from there rather than repeating thresholds here.
- **Standalone guidance (when `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) is absent):** split into vertical pull requests (code, tests, and docs together) in waves with contracts and hand-maintained shared files before dependent work; let disjoint work run beside contracts and regenerate disjoint generated outputs after syncing with `main`; allow several contributors inside one pull request only under one integrating builder on builder-owned paths during the building phase (contributors use their own worktrees/branches or return patches with no item moves or PR writes); give each normative rule one home written by one author; keep overlapping files and hard or blocked work sequential; serialize PRs touching hand-maintained shared indexes or decision-record numbering.

## Procedure

1. **Build the Confirm decision-to-PR plan.** Map each confirmed decision and case id in the Confirm pull request plan to its pull request and planned consumer files, seeding **the orchestrator's task coverage map** (`SKILL.md` step 2).
2. **Group cohesive work into vertical slices.** Plan code, tests, and docs together inside each topic pull request, assigning each normative rule to its single home and author as `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) ("Delivery shape and boundaries") directs.
3. **Plan waves, shared files, and record numbering.** Separate contracts, hand-maintained shared files, serialized decision-record restatements, and generated outputs from disjoint sources, and order their waves per `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) ("Delivery shape and boundaries", "What can run in parallel", and "What must not"). When allocating numbers for serialized decision-record pull requests, check existing records and open pull requests immediately before building each pull request.
4. **Schedule parallel and sequential dispatches.** Plan independent dispatches up to the concurrency and quota limits in `SKILL.md` step 2 ("Plan"), and sequence overlapping non-generated files or hard and blocked work per `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) ("What must not", marking later tracked items `blocked` on the upstream merge; only dependent work on different files may go on earlier, where waiting would stall the work, as the [GitHub place file](places/github.md) says).
5. **Plan multi-contributor splits inside one pull request.** Where one pull request uses several contributors, plan the integrating builder, contributor worktrees or patches, builder-phase path boundaries, and post-build hand-offs according to `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) ("Delivery shape and boundaries" and "What must not"), `agents/protocols/lifecycle.md` (optional integration: lifecycle-protocol), `references/review-tiers.md`, `references/request-review.md`, and `references/finish-review.md`.
6. **Plan the trial merge.** Before the hand-back, all units are put together in a scratch copy as `SKILL.md` step 2 says. Name the order in the plan.

## Dispatch table

| Situation | Split and wave plan | Parallel vs sequential | Protocol and skill home |
|---|---|---|---|
| Small cohesive change | Plan one topic as one vertical slice | Sequential (single builder) | Delivery and hand-offs per `parallel-work.md`, `lifecycle.md`, `review-tiers.md`, `request-review.md`, and `finish-review.md` |
| Contract or hand-maintained shared file plus consumers | Wave 1: contract or shared file; Wave 2+: dependent slices; disjoint slices beside Wave 1 | Dependent slices wait on Wave 1 merge, unless they edit different files and waiting would stall the work (dependent pull requests, [GitHub place file](places/github.md)); disjoint slices beside Wave 1 | Dependencies, generated outputs, and regenerated-head review per `parallel-work.md`; concurrency per `SKILL.md` step 2 |
| Policy/rule-text change or decision-record restatements | Plan each topic separately and identify shared hand-maintained indexes or decision-record series | Sequential across PRs touching the same shared index or numbering; parallel when files and rules are disjoint | Single rule home, path ownership, and pre-build open-PR number checks per `parallel-work.md` |
| One vertical pull request with several contributors | Sequence contract/shared files, then disjoint contributor slices, then integration | Contributors in own worktrees/branches or patches; shared/overlapping edits through integrating builder | Contributor limits, building-phase exclusivity, and orchestrator/reviewer hand-offs per `parallel-work.md`, `lifecycle.md`, `review-tiers.md`, `request-review.md`, and `finish-review.md` |
| Overlapping non-generated files or hard/blocked work | Put upstream slice ahead of dependent slice | Sequential | Mark later tracked work `blocked` on upstream merge per `parallel-work.md`. Overlapping files always wait while merges happen during the run, and hard or blocked work always waits. Only other dependent work may start early, as the [GitHub place file](places/github.md) says |
| Independent pull requests at different stages | Pair review of one PR with building disjoint PRs | Parallel across disjoint PRs | Concurrency limits, strict-reviewer cap, quota stops, and pause handling per `parallel-work.md`, `SKILL.md` step 2, and `request-review.md` |

## Worked examples

### Example 1: Code feature (shared schema, two consumers, tracked work items, and multi-contributor internal split)

Scenario: add a notification payload schema, update independent `email` and `webhook` adapters (with tests and docs), and track each pull request with work items generating `work/ACTIVE.md` (optional integration: work-tracker).

- **Wave 1 (contract slice).** Plan PR 1 with the notification payload schema, contract tests, and reference docs; schedule unrelated slices beside Wave 1 per `parallel-work.md` ("Delivery shape and boundaries").
- **Wave 2 (disjoint tracked slices).** Once Wave 1 merges, or earlier as dependent pull requests where waiting would stall the work ([GitHub place file](places/github.md)), dispatch builder A (`email` item and vertical PR) and builder B (`webhook` item and vertical PR) in separate worktrees within `SKILL.md` step 2 limits; handle the shared generated `work/ACTIVE.md` (optional integration: work-tracker) updates by syncing with `main`, regenerating, and reviewing the regenerated head per `parallel-work.md`.
- **Internal multi-contributor plan (inside the `email` PR).** Assign one integrating builder and separate code and test contributors inside the `email` PR, isolating worktrees/patches, integrating builder-owned paths, and running orchestrator docs hand-offs and Tier 2 reviewer commits strictly per `parallel-work.md`, `lifecycle.md`, and `references/finish-review.md`.

### Example 2: Policy or rule-text change across several files

Scenario: change a governance rule across a protocol, a skill reference, contributor docs, and two decision-record restatements editing the hand-maintained decisions index.

- **Single-home planning.** Assign the normative rule to one protocol home written by one author in Wave 1 and schedule pointer edits according to path ownership per `parallel-work.md` ("Delivery shape and boundaries").
- **Serialized decision-record planning.** Place the two decision-record restatement pull requests into sequential waves editing the hand-maintained index, checking existing records and open pull requests right before building each wave per `parallel-work.md`.
