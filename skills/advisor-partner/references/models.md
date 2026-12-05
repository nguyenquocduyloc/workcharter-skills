# Models by tier

Skills never name a model. They name a slot and the minimum model tier that slot needs. A tier is judged by capability, not by price or name.

## Tiers

- **high**: the strongest reasoning models available.
- **medium-high**: strong models that plan multi-step work and judge other agents' output reliably.
- **medium**: capable coding models that follow a precise brief.

## Slots and minimum tiers

| Slot | Minimum tier |
|---|---|
| advisor, sub-advisor, orchestrator | medium-high |
| builder, reviewer, cross-vendor reviewer | medium |

A cross-vendor reviewer comes from a different vendor than the builder. Use one when the project's review rules ask for it.

## Where the mapping lives

The mapping says which model, effort and start method each slot uses. It is one Markdown table with the columns Slot, Model, Effort and How to start. Look for it in this order and use the first that exists:

1. `~/.agents/models.md`, the owner's personal file. It is never committed; the owner edits it to change models in every project.
2. The project's `agents/models.md`, a committed default.
3. Neither: judge by the tier definitions above.

## Using it

- Start each agent with the model, effort and method its slot's row gives.
- If a row's model is below the slot's minimum tier, use a stronger one and say so in your report.
- If a slot has no row, judge by tier.
- If your tool cannot start the model, use the closest one it can start that meets the minimum. If none does, stop and ask. For the cross-vendor reviewer the closest model is never one from the builder's vendor: with no other vendor available, stop and ask.
- Never go below a slot's minimum to save cost.
