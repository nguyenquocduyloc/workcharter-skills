# Cases and delivery preparation

## Cases before Confirm

At `long`, offer case analysis for a high-risk trigger in the trusted case catalog or below. Record a decline in the plan. At `hardcore` and `extreme`, run the analysis before Confirm. Use the installed case and lens catalog, row statuses and split gate when available (optional integration: case-breakdown).

Without it, walk fidelity, outcome, people, assumptions and consistency. Check changes to rules, tests, trust, evidence, use, engineering and operations if they affect the outcome. Treat irreversible actions, security, privacy or secrets, authority, money, legal, safety or material third-party harm as high risk. For each material case record the trigger, expected behavior, enforcing rule and independent check. A blocking case or unresolved split gate stops Confirm. For high-risk cases first identify who decides and how the check can fail on a regression.

Standalone split gate: more than 30 distinct blocker or major cases forces a split before Confirm. Assign each case to a deliverable slice and recheck each slice's gates.

## Implementation at Confirm

Only Brief and Implement prepare execution. Present one proposed Implementation block for acceptance with the rest of Confirm, as short text lines:

- How it runs: “One agent builds, another reviews, and the builder fixes what the review finds.” Say it in these words, never `W1 Review loop`.
- The delivery way and reason, any orchestrator with its model and, in Brief, who will build or coordinate.
- Scope, success checks, required review and integration or publication steps.
- In plain words: after how many review rounds it stops (the backstop from the [quality-level decision table](components/quality-levels.md)), and for each delivery item what would stop it and what happens then (its kill criterion and fallback). Use the table's fields for any accepted defect.

## Choices at Confirm

Ask one question per choice, in this order. Label it with the heading, say plainly what it decides and list the default first.

| Heading | Decides | Options |
|---|---|---|
| `Quality` | How strictly the work is checked | The four levels, each with what it checks and which faults get fixed, at no intensity a number of review rounds. Default: the level the [quality-level table](components/quality-levels.md) uses when none is chosen. |
| `Builder` | Who does the work | “This session” (never in Brief: the user hands the brief on) and the model offers. Default: what the way needs. |
| `Faults` | Only at `hardcore`: which faults the user judges | “Those that stop the merge” (default) or “Also serious ones that do not stop it”, each with a short example |
| `Reviewer` | Who checks it in a fresh session | Offers the review rules allow. “No separate review” only if no rule needs one. |
| `The rest` | Whether the choices below keep their defaults, each shown here in plain words | “Keep them all” (default) or “I choose each” |

`The rest` covers these. If the user wants to choose, ask each as a question of its own:

| Heading | Decides | Options |
|---|---|---|
| `Reviews` | How many reviewers check each item | 1 (default) or 2, with one joint verdict per round |
| `At once` | How many agents work at once, and whether reviews of different aspects run side by side | What dependencies allow |
| `Focus` | What reviewers look at closely (pick any) | First “Keep the preselected”, naming the triggered lenses in plain words, then others to add |
| `Deadline` | When it must be done | “No deadline” (default) or “I will type a date” |
| `Where to look` | Where builders and reviewers may look; at `hardcore` and `extreme` asked alone | “Official sources” (default), “This computer only” or “The open web, official sources first” |

- First box: `Quality`, `Builder`, at `hardcore` `Faults`. Next box: `Reviewer`, with the models that suit the picked builder, `The rest`, at `hardcore` and `extreme` `Where to look`. `Reviewer` may join the first box when it has room and every offered reviewer and effort suits every offered builder.
- Always keep one slot of a box for the closing question. When a box cannot hold its group, or a question its options, keep the order, the ids and every option, and go on in the next box.
- Ask every question of these boxes, even after a general “use your recommendation”; never move one, or a choice under `The rest`, to the `📌` list. The `long` rule that you settle reversible technical details covers only choices outside these tables. A choice with a single possible option becomes a line in the block. Always ask `Builder` and `Reviewer`, except one the user handed you in their own words at `extreme`: record your pick and tell them its exact value.
- Read [model offers](model-offers.md) before you ask `Builder`. Offer models at or above the slot's [minimum tier](models.md), each with one short reason and its effort explained, such as “thinks longer and costs more (high effort)”. The builder pick sets the way. Check the picked builder and reviewer as a pair against the review rules, including same model, effort and cold reader. Whenever the pair does not fit or no longer fits, say so and ask `Reviewer` again.
- When the user chooses one or two independent reviews, by keeping the default too, the effective review tier is at least Tier 1, however small the change. Set it before dispatch and write it into every builder, reviewer and orchestrator brief. It holds for every pull request of the work, replacements included. The builder, this session included, stops at `review` and never finishes at Tier 0.
- With 2 `Reviews`, name one landing reviewer, who meets the tier's reviewer rules. Dispatch only that one in the reviewer role, with the reviewer brief and the landing procedure. Give the second, in its own fresh session, its own brief without them: the same head, the checks to make, and “Return evidence and findings only; change no file, commit no record, move no item, post no comment or status.” Tell the landing reviewer to commit the record, move the item and post the joint verdict only after that report has arrived. Every unresolved blocking finding blocks. “No separate review” records zero reviews, whatever `The rest` showed, and `Reviews` becomes a line in the block.
- In the first question, say that “Recommended” marks the default and picking it everywhere accepts every default. At `hardcore` and `extreme` add that the word after it is how sure you are.
- [The last box](components/advisor-recommendations.md#the-last-box) holds only accepting, no choice from the table. At `hardcore` and `extreme`: the statement and the block, naming each kill criterion and fallback, with “Accept (default)” or “No, I will say what to change”; the `📌` list; and the closing question. At `long` the second question also says what follows, in plain words, without a round count. “Accept” answers for the statement and the block only, and at `long` a yes only for what the box said; [the shared rule](components/advisor-rounds.md#when-confirm-is-complete) says when Confirm is complete. A preselected value without a submitted answer is no “Accept”.
- Never put permission to merge, release or spend in the block or these boxes. Afterwards ask each one the work needs as its own `🔒` question. Merging: [an earlier word](running.md#an-earlier-word-on-merging). Accepting every default grants none of them; say so in the last box, with what accepting starts: the brief in Brief, the work in Implement, and at `hardcore` and `extreme` only the step to Method Confirm.

Record every answer in the plan's `Implementation` section. Preselect triggered lenses by slug and keep added ones in their own plan field. Follow any applicable lens-selection authority. A triggered lens stays in scope unless the user makes a permitted removal with recorded risk and date. Core areas, and trust and security at Tier 2, always apply.

In Implement, read [running the work](running.md) in full before the work starts.
