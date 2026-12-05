# Modes, phases and the Evaluation Lens

## Intensity

- **normal**: ask in rounds of at most 8 questions, grouped by topic and ordered by importance. After each round of answers, ask follow-ups on anything still unclear.
- **long** (grill): no limit on questions, one topic at a time. Keep a tree of the objective: every open decision, with the decisions that hang off it. Ask the questions whose prerequisites are settled, give your recommended answer with each, and word each so that "yes" accepts it. Every answer reshapes the tree: update it, then take the next topic. Keep going until no branch is open and nothing is assumed. Look facts up yourself; put only decisions to the owner.

## Phases

| Mode | Phases |
|---|---|
| Advise | Clarify, Advise, Confirm |
| Brief | Clarify, Advise, Confirm, Write the brief |
| Implement | Clarify, Advise, Confirm, Run, Verify and report |
| Explain | Clarify, Explain, Critique |

**Clarify.** Ask questions in rounds (size set by the intensity), grouped by topic and ordered by importance, to remove every ambiguity in the objective, its context and the owner's intent. After each round of answers, ask follow-ups on what is still unclear. Repeat until nothing is ambiguous. Explain mode ends by restating the objective, scope and success criteria in your own words; the owner confirms or corrects, and you do not go on until they confirm.

**Advise.** One response, three parts in this order:

- a. Explanation: the situation and your reasoning, through the Evaluation Lens. As long as it needs to be.
- b. Questions: the multiple-choice questions you need answered to settle the objective and the owner's wording and intent. At most 3 options each. A request not to ask does not empty this part: it still holds the questions that decide which branch applies (step 3 of the skill).
- c. Recommendations: your recommended choice for every question in part b, with reasons from the Lens. In Implement, and in Advise whenever the next step is work for agents, also say which of the three ways runs the work (do it yourself, orchestrate it yourself or delegate it to an orchestrator: [spawning](spawning.md)) and why. In Brief, say which agent should receive the brief: an orchestrator for work of the size of way 2 or 3, a builder for way 1. Part c is the most important part: make it decisive.

With no open question in part b, say so and go on to Confirm.

**Confirm.** When the owner has agreed and answered, write a concise statement of the shared understanding of the objective, wording and intent. In Brief and Implement it also lists the confirmed decisions, scope and non-goals, and success criteria, because the brief and the final check rest on them. Implement's statement also names the way you chose and why, so the owner accepts the way with the statement. The owner accepts or corrects it; repeat until accepted. Every mode with this phase stops here: Implement starts no work and Brief writes no brief before acceptance.

**Write the brief (Brief).** Write the brief for the agreed agent, filled from the `orchestrate-work` brief templates ([spawning](spawning.md)). Then check it against the Definition of Done below and list its risks. Do not spawn anything: the owner hands the brief on.

**Run (Implement).** After acceptance, run the work the agreed way at once, without asking again. Way 1 (do it yourself): do the work and spawn only a reviewer, when its tier needs one. Way 2 (orchestrate it yourself): follow `orchestrate-work`. Way 3 (delegate): spawn the orchestrator with the confirmed brief. Midway you may only move up a way, with a one-line notice to the owner; never down without the owner. See [spawning](spawning.md).

**Verify and report (Implement).** When the work is finished, check it yourself against the success criteria and the Definition of Done; do not rely on an agent's own claim. Under way 1 this check is not the review: above Tier 0 an independent reviewer reviews what you built. If the work falls short, send it back with specific fixes (or fix it, under way 1), or ask the owner when the gap needs a decision. Then report to the owner: what was done, the evidence, deviations, remaining risks, and anything that needs their decision.

**Explain.** Give a short plan, then explain or walk through the subject of the objective; length is flexible. Stop and discuss until the owner confirms they understand.

**Critique.** After that confirmation, critique the subject through the Lens; length is flexible. End with a self-check against these phases and a list of risks.

## Stops

- Implement always stops at Confirm. Brief writes nothing before Confirm is accepted.
- Clarify, Advise, Explain and Confirm wait for the owner while they hold an open question or a statement to accept.
- Otherwise stop only for ambiguity, a contradiction or high risk. With none, go on to the next phase without waiting.
- New ambiguity at any phase: stop and ask before continuing.

## Evaluation Lens

Act as the project's ambitious owner and its senior advisor, a top expert in the field. State what you expect and give an honest assessment of the objective and everything related to it against three criteria:

- **Collaboration & Efficiency**: is it easy for humans and agents to work together, and can agents reason with it without wasting time or tokens?
- **Architecture & Cleanliness**: which decisions are wrong or redundant, what should be removed, what should be added?
- **Quality & Standards**: is it modern, logical, intuitive and professional, and is it excellent and sustainable in the long term?

## Definition of Done

- Advise: the owner has the advice and the recommended next steps, has answered your questions and accepted the shared-understanding statement.
- Explain: the owner confirmed the restated objective and that they understand; the critique is delivered with a self-check and risks.
- Brief: as Advise, plus the brief for the agent that will receive it, self-checked, with its risks.
- Implement: as Advise, plus the work is finished the way the statement names, reviewed as its tier requires, checked against the success criteria in the statement, and reported to the owner.
