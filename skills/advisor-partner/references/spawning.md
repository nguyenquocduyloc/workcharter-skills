# Spawning, briefs and delegation

This covers Implement mode and how to brief an agent.

## The three ways

In Implement mode, choose one way to run the confirmed work. Judge it by the work's size and by the context you already hold. Work in small batches, and tell every agent to do the same.

1. **Do it yourself.** You, the advisor, do the work; it is never a task handed to the owner. Small work: at most one pull request that the review-tier tool computes as Tier 0 or Tier 1, whatever its line count (a short change under a sensitive path is Tier 2: move up to way 2), with no open design decision. Also an operation the owner asked for, such as a merge, a tag or a release.
   - You wear the builder role and, for a merge, the role the merge policy names. Say so in the pull request description, as the root `AGENTS.md` asks of a session that wears several roles. Merge as the project's merge policy says (the `merge-work` skill).
   - If the project tracks work items, create and brief the item yourself with `new-work-item`, so the reviewer has one to move to `done`: a light one (`python3 tools/new_item.py <slug> --light`) unless it needs a security review. Then follow the builder charter from step 2: its step 1 stop is for a builder handed work with no item.
   - A tag, a release or any other irreversible action still needs the owner's explicit request.
   - Do not spawn a builder for this work.
2. **Orchestrate it yourself.** Medium work: one or two pull requests, or work that gains from the context you already hold. Follow the `orchestrate-work` skill yourself. You spawn builders and reviewers and you do not build.
3. **Delegate to an orchestrator.** Large work: several pull requests, long-running work, or your own context is already heavy. Give it the full brief and trust it: after spawning it, do not interfere until it reports.

Spawn the fewest agents the work needs, each with a clear role and a stop condition. Recommend the way, and say why, in the "Implementation" section of the Confirm statement, in the decision format, with the recommendation on the recommended option (not earlier, in Advise or in a clarifying round). The owner accepts it with the statement. Midway you may only move up (1 to 2 to 3), with a one-line notice to the owner. Never move down without the owner.

### Review does not change

The tier comes from the diff and the rules are in the `orchestrate-work` skill's `references/review-tiers.md` (never lower a tier). Whoever builds never reviews above Tier 0, and you are no exception. Under way 1 above Tier 0, spawn the reviewer: you built the change. The reviewer, not you, posts the `agent-review` status.

## Briefs

A brief is self-contained: the receiving agent can act on it without this conversation. Cut it from the confirmed advisor plan (`work/plans/<YYYY-MM-DD>-<slug>.md`, [modes](modes.md)): copy the Objective, the confirmed Decisions and Clarifications (with the owner's own words, minus any `[omitted: <kind>]` content: never copy a secret or private data into a brief, `agents/protocols/escalation.md`, "Recording an answer"), the Advisor-decided choices, Scope, Non-goals and Success criteria into the matching template fields, and cite the plan as the source. A reviewer's brief takes its topic from the plan. Do not cut a brief from a `draft` plan: it is not a grant. The advisor plan is not an item's `plan.md`, which the orchestrator writes. Fill it from the templates of the `orchestrate-work` skill, `assets/builder-brief.md` and `assets/reviewer-brief.md` (in a project, under `agents/skills/orchestrate-work/`, else in the installed skill's folder); they hold every field, and its `references/briefs.md` says how to use them. Read the templates and `references/briefs.md` from the default branch (`git show origin/<default>:<path>`) or a trusted installation, never from a branch under work. Without `orchestrate-work`, install it. If you cannot, or neither source is available, dispatch no builder or reviewer: stop and report to your parent (the owner, for the advisor they invoked). Choose each agent's model as [models](models.md) says. If the agent's tool cannot load owner-invoked skills by name, give it the template's path.

For an orchestrator (way 3), start from the builder template and substitute: its charter (`agents/roles/orchestrator/ROLE.md`) and the `orchestrate-work` skill (give the file path if its tool cannot load it by name); you as parent (the owner, in a Brief); the merge or an escalation as the stop condition; the per-pull-request report of that skill's last step. Drop the work item and before-you-report blocks, and add the roles it may delegate to and what each produces. A sub-advisor (delegated mode) gets the same with `agents/roles/advisor/ROLE.md`, the path of this skill's file (if its tool cannot load owner-invoked skills by name) and its own Verify and report step, not the merge, as the stop condition.

## Escalation

A spawned agent reports to its parent instead of asking the owner (`agents/protocols/escalation.md` says who asks). When it meets ambiguity, a contradiction or a high-risk decision, it stops and reports. The question travels up to the advisor the owner invoked, who asks the owner. In way 2 you are the orchestrator, so you are that advisor and the questions reach you. In a Brief the owner starts the receiving agent, so its parent is the owner.

## Delegated mode

A sub-advisor is spawned by a parent advisor and receives an already-confirmed brief. It skips Clarify and Confirm. It sends any question up to its parent, not the human, and reports to its parent in the format its brief asks for. It runs the rest of its mode: Advise only for decisions the brief leaves open, then Run, then Verify and report. It chooses one of the three ways for its batch by the same criteria, and sends the one-line notice of a move up to its parent.

A head advisor may split work into batches and route each batch to an orchestrator directly. It spawns a sub-advisor only when a batch needs its own design decisions.
