# Models and agents to offer

Collect the options for `Builder` and `Reviewer` from these sources and leave out what does not fit the slot or [where agents start](components/advisor-recommendations.md#where-agents-start) excludes. Show the one you recommend first and the rest in this order.

1. The models the [mapping](models.md#where-the-mapping-lives) names. A row that only describes a capability names none.
2. The user's own configured agents outside the project, such as those in their home folder, whose description fits the slot.
3. A fresh agent on this session's model, which starts without this conversation. With no mapping and no agents, this one is enough. When your tool can start none, offer a new session that the user opens.
4. Another model this tool can start, only as the last option. Say that it is outside the user's own list or, when they have none, call it “another model this tool can start”. Say if it costs more. Never recommend it.

- **A typed pick.** The user can always type another model or an agent of their own, within the same rules. A free-text field that is always in the box is enough; without one, add “I will type it”.
- **Where to look.** Only in the listing or the agent folders of the tool that would start it, never in your memory. Show the model and the effort of each. When an agent names no model, say so and count it as this session's.
- **Another provider.** When a model runs at another provider than this session's, its option says that this provider then receives the project's text.
- **Not listed.** If the tool gives a list of models, leave out a mapped one that is not in it, and say so in one line. If it gives no list, offer the mapped ones as “not tried here yet”.
- **Required review.** For a review the project requires, the review rules decide first. If they call for a model from source 4, say so, recommend none, and offer another only with the user's recorded acceptance.
- **Reviewer.** In every other case recommend one from sources 1 to 3 whose model differs from the builder's and that the review rules allow. Compare the models that will run, not the names of the agents. When those sources leave only the builder's model, recommend that and say on that option that it may miss the same mistakes. If none qualifies, recommend none, explain why and offer the eligible alternatives.
- **A pick that fails to start.** Ask that question again, without the failed one, and say what failed. Never swap it for another yourself. With nobody there, hold that part and go on with the rest.
