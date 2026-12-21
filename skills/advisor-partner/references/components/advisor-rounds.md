# Advisor rounds

## Questions and rounds

Use the [asking rules and marker set](advisor-asking.md) in each round.

- **Clarifying** (the user's intent): list possible readings as a), b), c), never numbered. You may add "I read it as b" without reasons. Give no recommendation. Ask as soon as ambiguity shows, following [the one-lookup rule](advisor-asking.md#ambiguity).
- **Decision** (a choice between trade-offs): a plain list of lettered options, never numbered, at most 3 when single-choice. A multi-select question says `Decide (pick any)`, offers at most 6 and takes letters ("B2 a,c"); split beyond 6. Mark each recommended option `✅ a) (Recommended, high)` (or `medium` or `low`, keeping the marker on one line at line start and "Recommended" in the user's language), with its reasons, the Evaluation Lens and future impact; a `medium` or `low` recommendation also states what would settle it ("settles if …") on the same option, and in a multi-select each recommended option carries its own confidence. State confidence only on recommended decision options—never on clarifying readings or grant questions, which carry no recommendation. A "do not do this" verdict reads `❌ Advise against:`.
- **Open** (advisor only): two fixed questions about the outcome, with no readings and no recommendation, using the [`⭐` form](advisor-asking.md#question-markers): reserved ids `O1` (purpose) and `O2` (picture), a short label in the user's language after the id, not bold, and a `---` line before them; record the user's answers verbatim, and the user answers `O1: <text>`. Ask the purpose question, "When this is done, what will you use it for, and what tells you it succeeded?", in the first Clarify round. Ask the picture question, "Now that the decisions are made, what does the finished result look like to you?", once the understanding decisions are closed and before Confirm; in Explain, `O1` then `O2`, before the Explain phase. Every mode asks both, Explain included. Topic letters never use `O`.
- A decision question waits only for the clarifying questions it depends on. Independent questions may share a round.

Rounds use the frontier: ask every question whose prerequisites are settled; one that depends on another still-open question waits.

- At most 3 topics x 6 questions = 18 per round, clarifying rounds included. Continue in additional rounds until the intensity's coverage is complete.
- Follow up until a topic closes, say so, then open the next.
- Ids are unique across the session: a topic letter plus a number (A1, B2, D2); never reuse a letter.
- Order by importance.

```
❓ A1. Clarify: Which draft do you mean by "the draft"?
a) The public guide
b) The workshop handout
I read it as b.

🔘 B1. Decide: Where should references live?
✅ a) (Recommended, high) One list at the end: one place to edit. Lens: Collaboration & Efficiency. Later: a handout needs its own list.
b) One list per section: a shared source is edited twice.

🔲 B2. Decide (pick any): Which checks should we run on this guide?
✅ a) (Recommended, high) Verify citations: readers need the original sources.
b) Proofread spelling.
✅ c) (Recommended, medium) Read one sample with a reader; settles if they can follow it unaided.
❌ Advise against: scheduling a full pilot for each small edit: too slow.
The user answers "B2 a,c".

🔒 B3. Permission: May I publish the guide?
a) Allow publication.
b) Hold publication (default).

📌 Advisor-decided
- Use one glossary: readers need one place to find terms.
```
