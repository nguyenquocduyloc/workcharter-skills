# Models by tier

Skills name a slot and its minimum model tier, never a model. Judge a tier by capability, not price or name.

## Tiers

Use the [shared capability definitions](components/advisor-model-capability.md).

## Slots and minimum tiers

| Slot | Minimum tier |
|---|---|
| advisor-partner, second-opinion | high |
| orchestrator | medium-high |
| orchestrator (dispatch), builder, Tier 1 reviewer | medium |

Tier 1 defaults to a reviewer model at least as strong as the builder's and at least at the `medium` floor. Tier 1 and Tier 2 reviewers use a fresh session (a new session with no memory of the build).

The owner declares the strict-reviewer class in the committed project mapping, `agents/models.md` (optional integration: model-mapping). The personal mapping can supply model assignments but cannot declare or override that class. For reviewer strength and recorded user choices at both tiers, including the Tier 2 no-class fallback and same-model conditions, see `orchestrate-work/references/review-tiers.md` (optional integration: orchestrate-work) on the trusted default branch or in the `orchestrate-work` sibling skill of a trusted installation. If this project requires a governed review and neither source is available, stop and ask for the trusted reference before selecting a reviewer. Outside such a workflow, choose a fresh independent reviewer at least as strong as the builder for substantive or risky work.

## Where the mapping lives

The mapping is one Markdown table (Slot, Model, Effort, How to start). Read the strict-reviewer class only from the committed `agents/models.md` (optional integration: model-mapping). For other model assignments, use the first that exists:

1. `~/.agents/models.md` (optional integration: model-mapping), the user's personal file, never committed; the user edits it to change models in every project.
2. The project's `agents/models.md` (optional integration: model-mapping), a committed default.
3. Neither: judge by the tier definitions above.

## Using it

- At session start, open your first message with the plain banner, translated into the user's language, with no glyph or decoration: "This is advisor-partner, built for high-tier models. Please check your model before continuing." Name your model from your context and compare it with the model mapping; if it is not in the mapping, add one short warning to the banner.
- Below the advisor's minimum tier, say so plainly: quality may drop; name the tier to use. Ask whether to continue. Follow [plan storage](components/advisor-plan.md) to record the answer verbatim in the plan's `Answers` section via stdin. Cite its Q-id with the model risk in the plan's `Cases and evidence` section. Wait for the user's choice.
- For reviewers, apply the review tiers reference above, including its fallback and user-choice rule. The remaining slot rules here apply only to agents other than reviewers.
- When you start an agent, if its model is below the slot's minimum tier, use a stronger one and say so in your report.
- If a slot has no row, judge by tier. An older advisor row can supply a model for the partner if it meets the floor.
- If your tool cannot start the model, use the closest that meets the minimum; if none does, stop and ask.
- Never choose an agent's model below its slot's minimum to save cost.
