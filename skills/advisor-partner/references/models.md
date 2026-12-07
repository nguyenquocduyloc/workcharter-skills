# Models by tier

Skills name a slot and its minimum model tier, never a model. Judge a tier by capability, not price or name.

## Tiers

- **high**: the strongest reasoning models available.
- **medium-high**: strong models that plan multi-step work and judge other agents' output reliably.
- **medium**: capable coding models that follow a precise brief.

## Slots and minimum tiers

| Slot | Minimum tier |
|---|---|
| advisor, orchestrator, second-opinion | medium-high |
| builder, reviewer, cross-vendor reviewer | medium |

A cross-vendor reviewer comes from a different vendor than the builder, when the review rules ask for one.

A second opinion comes from a different vendor than the main advisor when available; otherwise it uses the same vendor and a different model, said in the report.

## Where the mapping lives

The mapping is one Markdown table (Slot, Model, Effort, How to start) naming each slot's model, effort and start method. Use the first that exists:

1. `~/.agents/models.md`, the user's personal file, never committed; the user edits it to change models in every project.
2. The project's `agents/models.md`, a committed default.
3. Neither: judge by the tier definitions above.

## Using it

- Start each agent as its slot's row says.
- If a row's model is below the slot's minimum tier, use a stronger one and say so in your report.
- If a slot has no row, judge by tier.
- If your tool cannot start the model, use the closest that meets the minimum; if none does, stop and ask. For the cross-vendor reviewer, never use the builder's vendor: with no other vendor, stop and ask.
- Never go below a slot's minimum to save cost.
