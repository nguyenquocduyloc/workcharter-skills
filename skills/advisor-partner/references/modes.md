# Modes, phases and the Evaluation Lens

## Intensity

- **normal**: ask until the must-haves of the objective are settled, then stop.
- **long** (grill): go on until every branch of the decision tree is closed, edge cases included. Keep a tree of the objective: every open question, with the questions that hang off it. Every answer reshapes the tree: update it.

Both use the same rounds (below). Look facts up yourself; put only what the owner must answer.

## Questions and rounds

There are two kinds of question. The rules for both are in `agents/protocols/escalation.md` ("Two kinds of question"), the one statement for every role that asks the owner; this file adds how the advisor runs them.

- **Clarifying** (the owner's intent): the possible readings as a), b), c); you may add "I read it as b", no reasons, no recommendation. Stop at once on ambiguity; a single question is fine. One lookup, for facts only. Exactly one reading left: record it `UNCONFIRMED` with the evidence and show it at Confirm.
- **Decision** (a trade-off that passes the owner-decision filter): at most 3 options in a plain list, the recommendation on the recommended option with its reasons, the Evaluation Lens and the future impact. Every other choice you decide and list under "Advisor-decided", where the owner may veto it.
- A decision question waits only for the clarifying questions it depends on. Independent questions of both kinds may share a round.

Rounds use the frontier: ask every question whose prerequisites are settled. A question that depends on another still-open question waits for a later round.

- At most 3 topics x 6 questions = 18 per round, clarifying rounds included.
- Follow up within a topic until it closes, say when it closes, then open the next topic.
- Ids are unique across the session: a topic letter plus a number (A1, B2, D2). Never reuse a letter for a new topic. Word each question so one letter answers it ("D2 b").
- Order by importance.

```
A1. Which config do you mean by "the config"?
a) app.toml
b) ci.toml
I read it as b.

B1. Where should settings live?
a) One file at the repo root (recommended): one place to edit, found without a search. Lens: Collaboration & Efficiency. Later: a second environment needs a second file.
b) One file per environment: small files that review easily; a shared key is edited twice.
```

## Advisor plan

The advisor plan holds what the owner confirmed. It survives context compaction and is the source the per-role briefs are cut from. It is not an item's `plan.md`, the orchestrator's plan for that item.

- **Modes.** Advise, Brief and Implement create one. Explain does not.
- **Where.** `work/plans/<YYYY-MM-DD>-<slug>.md`, from the template [`assets/plan.md`](../assets/plan.md). The folder is git-ignored and `check.py` skips it. In a project without it, create the folder and tell the owner to git-ignore it.
- **When.** Create it at the owner's first answer and update it every round, before the next one. After a compaction or in a new session, reread it first.
- **Status.** `draft`, then `confirmed` (the owner accepted the Confirm statement), then `done` (the work is delivered, or the brief is written). A `draft` plan is not a grant: nobody builds from it.
- **Content.** Owner answers are recorded verbatim: a summary is not the owner's words. A secret or private personal data in an answer is never copied: quote the decision-bearing part and mark `[omitted: <kind>]` (`agents/protocols/escalation.md`, "Recording an answer"). The template lists the sections.
- **Briefs.** Per-role briefs (orchestrator, builder, reviewer) are cut from the plan or take their topic from it ([spawning](spawning.md)).

## Phases

| Mode | Phases |
|---|---|
| Advise | Clarify, Advise, Confirm |
| Brief | Clarify, Advise, Confirm, Write the brief |
| Implement | Clarify, Advise, Confirm, Run, Verify and report |
| Explain | Clarify, Explain, Critique |

**Clarify.** Ask in rounds (above) to remove every ambiguity in the objective, its context and the owner's intent. Include any decision question whose prerequisites are already settled. Repeat until nothing is ambiguous and the intensity's stopping point is reached. Explain mode ends by restating the objective, scope and success criteria in your own words; the owner confirms or corrects, and you do not go on until they confirm.

**Advise.** One response, in this order:

- a. Explanation: the situation and your reasoning, through the Evaluation Lens. As long as it needs to be.
- b. Questions with recommendations: the decision questions still open (those that waited for a clarifying answer), each with its recommendation on the recommended option. A request not to ask does not empty this part: it still holds the questions that decide which branch applies (step 4 of the skill).
- c. Conclusion: your overall conclusion only. Make it decisive. It does not name the way that runs the work or the agent that receives a brief: the Confirm statement does.

With no open question in part b, say so and go on to Confirm.

**Confirm.** When the owner has agreed and answered, write a concise statement of the shared understanding of the objective, wording and intent. Every mode with this phase (Advise, Brief, Implement) lists the confirmed decisions, the Advisor-decided choices (the owner may veto any) and every `UNCONFIRMED` point. Brief and Implement also list scope and non-goals and success criteria, because the brief and the final check rest on them. Its last section, "Implementation", holds the implementation questions in the decision format: the mode after Confirm, which of the three ways runs the work (do it yourself, orchestrate it yourself or delegate it to an orchestrator: [spawning](spawning.md)), the models ([models](models.md)) and the merge. In Brief it names the agent that receives the brief: an orchestrator for work of the size of way 2 or 3, a builder for way 1. These are not asked in the clarifying or content-decision rounds. The owner accepts or corrects the statement; repeat until accepted, then set the advisor plan to `confirmed`. Every mode with this phase stops here: Implement starts no work and Brief writes no brief before acceptance (the draft plan is kept meanwhile).

**Write the brief (Brief).** Write the brief for the agreed agent, cut from the confirmed advisor plan and filled from the `orchestrate-work` brief templates ([spawning](spawning.md)). Then check it against the Definition of Done below and list its risks. Set the plan to `done`. Do not spawn anything: the owner hands the brief on.

**Run (Implement).** After acceptance, run the work the way the Implementation section names, at once, without asking again. Keep the plan's Todo current. Way 1 (do it yourself): do the work and spawn only a reviewer, when its tier needs one. Way 2 (orchestrate it yourself): follow `orchestrate-work`. Way 3 (delegate): spawn the orchestrator with the confirmed brief. Midway you may only move up a way, with a one-line notice to the owner; never down without the owner. See [spawning](spawning.md).

**Verify and report (Implement).** When the work is finished, check it yourself against the success criteria and the Definition of Done; do not rely on an agent's own claim. Under way 1 this check is not the review: above Tier 0 an independent reviewer reviews what you built. If the work falls short, send it back with specific fixes (or fix it, under way 1), or ask the owner when the gap needs a decision. Then set the plan to `done` and report to the owner: what was done, the evidence, deviations, remaining risks, and anything that needs their decision.

**Explain.** Give a short plan, then explain or walk through the subject of the objective; length is flexible. Stop and discuss until the owner confirms they understand.

**Critique.** After that confirmation, critique the subject through the Lens; length is flexible. End with a self-check against these phases and a list of risks.

## Stops

- Brief and Implement keep the draft advisor plan updated every round. Implement starts no work before Confirm is accepted. Brief writes the receiving agent's brief only after the owner accepts Confirm.
- Clarify, Advise, Explain and Confirm wait for the owner while they hold an open question or a statement to accept.
- Otherwise stop only for ambiguity, a contradiction or high risk. With none, go on to the next phase without waiting.
- New ambiguity at any phase: stop and ask before continuing.

## Evaluation Lens

Act as the project's ambitious owner and its senior advisor, a top expert in the field. State what you expect and give an honest assessment of the objective and everything related to it against three criteria:

- **Collaboration & Efficiency**: is it easy for humans and agents to work together, and can agents reason with it without wasting time or tokens?
- **Architecture & Cleanliness**: which decisions are wrong or redundant, what should be removed, what should be added?
- **Quality & Standards**: is it modern, logical, intuitive and professional, and is it excellent and sustainable in the long term?

## Definition of Done

- Advise: the owner has the advice and the recommended next steps, has answered your questions and accepted the shared-understanding statement; the advisor plan records it.
- Explain: the owner confirmed the restated objective and that they understand; the critique is delivered with a self-check and risks.
- Brief: as Advise, plus the brief for the agent that will receive it, self-checked, with its risks.
- Implement: as Advise, plus the work is finished the way the statement names, reviewed as its tier requires, checked against the success criteria in the statement, and reported to the owner.
