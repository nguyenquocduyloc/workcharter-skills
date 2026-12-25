# Asking the user

Use the shared [ambiguity, markers and stops](components/advisor-asking.md) with [rounds and outcome questions](components/advisor-rounds.md). This file says, for every intensity and every phase, who decides an open point and whether you wait. Other files point here, and the rules that go before it are named under [what goes first](#what-goes-first). Where the user sees your own choices, and the check before you deliver, stand in the shared [plan rules](components/advisor-plan.md#show-your-own-choices).

## Who decides an open point

Sort every open point before each round, clarifying ones included. Sort a point that comes up later the same way: after Confirm, while you write a brief and while the work runs.

1. **Settled.** A source you checked settles a fact, or the user's own answer, also one recorded in the plan or an accepted ADR, settles the point. A pick settles a detail only when a source you checked shows that it leaves no other choice for that detail. Until you have checked the version you will use, every configurable or unknown detail stays open: name the evidence that is missing. What the user already answered about the detail stays until they change it. A source never settles what the user meant. A recorded answer must pass the [source check](components/advisor-asking.md#ambiguity).
2. **The user's.** One of these criteria applies:
   - It is about what the user meant or wants.
   - It changes the goal, scope or priority.
   - It is one-way or costly to reverse, including deleting data or history, publishing or sending to real people, spending, touching production, credentials or personal data, or changing access.
   - It is a [user-only choice](components/advisor-plan.md#show-your-own-choices): access, credentials, personal information, money or lost data.
   - It needs facts only the human has (taste, budget, a deadline).
   - It contradicts an accepted ADR.
   - At `hardcore` or `extreme`, it is a method or a technical choice, however small or easy to reverse.
3. **Yours.** A technical or other reversible choice inside your role that meets no criterion above.

In doubt, it is the user's. A permission and a change to one of the user's ideas are always the user's. If the user named a mechanism or an idea, say what you would replace or leave out and ask first, even when the visible result stays the same. You do the sorting: a class an agent's report gives is only a proposal.

## What goes first

These rules go before the sort, at every intensity:

- **A question another rule requires** is asked as that rule says, such as the outcome questions, whether to bring in other advisors, a question family, the case offer, the second opinion, the choices at Confirm, a [fault the user judges](running.md#faults-the-user-judges), an acceptance, Method Confirm and each permission.
- **A run under a grant** the user gave you in this session (optional integration: grant-authority): follow its rules. Decide a reversible detail yourself, a technical one included, log it, go on, and name it in the final report. These stay held for the user unless the grant names them: a change to the goal, the scope or anything the user picked or named, a new action, a permission, a [user-only choice](components/advisor-plan.md#show-your-own-choices), and whatever is one-way or costly. Go on with the work that does not depend on them, and with what [holds without an answer](components/advisor-asking.md#what-becomes-a-question).
- **One reading left.** When the [one lookup](components/advisor-asking.md#ambiguity) leaves exactly one reading of what the user meant, record it as `UNCONFIRMED` and show it at Confirm. After Confirm, ask before work depends on it.
- **A rule that says to act and tell the user**, such as moving up a way, replacing a model below its minimum tier or the [quality-level table](components/quality-levels.md) on fixing, recording or falling back: do that. A method, builder or reviewer the user picked still changes only with their answer.
- **A blueprint detail the user handed you** at `extreme`, the builder or reviewer included: [decide it](extreme.md#co-design-the-execution-blueprint).

## What you do with it

- **Settled:** do not ask. Cite it where you use it.
- **The user's:** ask, and wait for the answer before you use the point, in every phase, Run included. When they cannot answer, [this holds](components/advisor-asking.md#what-becomes-a-question). Reopen a confirmed decision it changes. At `long`, ask about the result the user will notice, not the mechanism behind it, unless the mechanism is a user-only choice. At `hardcore` and `extreme`, also follow [the hardcore question rules](hardcore.md).
- **Yours:** decide it, then [record it and show it for veto](components/advisor-plan.md#show-your-own-choices).
