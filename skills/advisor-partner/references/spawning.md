# Spawning, briefs and delegation

This covers Implement mode and how to brief an agent.

## The three ways

In Implement mode, choose one way to run the confirmed work. Judge it by the work's size and by the context you already hold. Work in small batches, and tell every agent to do the same.

1. **Do it yourself.** You, the advisor, do the work; it is never a task handed to the user. Small work: at most one pull request that the review-tier tool computes as Tier 0 or Tier 1, whatever its line count (a short change under a sensitive path is Tier 2: move up to way 2), with no open design decision. Also an operation the user asked for, such as a merge, a tag or a release.
   - You wear the builder role and, for a merge, the role the merge policy names. Say so in the pull request description, as the root `AGENTS.md` asks of a session that wears several roles. Merge as the project's merge policy says (the `merge-work` skill).
   - If the project tracks work items, create and brief the item yourself with `new-work-item`, so the reviewer has one to move to `done`: a light one (`python3 tools/new_item.py <slug> --light`) unless it needs a security review. Then follow the builder charter from step 2: its step 1 stop is for a builder handed work with no item.
   - A tag, a release or any other irreversible action still needs the user's explicit request.
   - Do not spawn a builder for this work.
2. **Orchestrate it yourself.** Medium work: one or two pull requests, or work that gains from the context you already hold. Follow the `orchestrate-work` skill yourself. You spawn builders and reviewers and you do not build.
3. **Delegate to an orchestrator.** Large work: several pull requests, long-running work, or your own context is already heavy. Give it the full brief and trust it: after spawning it, do not interfere until it reports.

Spawn the fewest agents the work needs, each with a clear role and a stop condition. Recommend the way, and say why, in the "Implementation" section of the Confirm statement, in the decision format, with the recommendation on the recommended option (not earlier, in Advise or in a clarifying round). The user accepts it with the statement. Midway you may only move up (1 to 2 to 3), with a one-line notice to the user. Never move down without the user.

### Review does not change

The tier comes from the diff and the rules are in the `orchestrate-work` skill's `references/review-tiers.md` (never lower a tier). Whoever builds never reviews above Tier 0, and you are no exception. Under way 1 above Tier 0, spawn the reviewer: you built the change. The reviewer, not you, posts the `agent-review` status.

## Briefs

Copy the confirmed PR round budget, per-thread cap, concurrency ceiling and per-lens review choice from Implementation into each brief, including the orchestrator's. Record serial execution or the maximum number of concurrent agents.

Copy the added lens slugs from Implementation and the confirmed plan reference into each brief's `Added lenses` field. Use the field in the `orchestrate-work` builder and reviewer brief templates.

A brief is self-contained: the receiving agent can act on it without this conversation. Cut it from the confirmed advisor plan (`work/plans/<YYYY-MM-DD>-<slug>.md`, [modes](modes.md)): copy the Objective, the confirmed Decisions and Clarifications (with the user's own words, minus any `[omitted: <kind>]` content: never copy a secret or private data into a brief, `agents/protocols/escalation.md`, "Recording an answer"), the `## Terms` section, the Advisor-decided choices, Scope, Non-goals and Success criteria into the matching template fields, put the `Outcome picture` (the user's two answers to the open outcome questions) under `Objective` in a builder brief and under `What to review` in a reviewer brief, and cite the plan as the source. A reviewer's brief takes its topic from the plan. Do not cut a brief from a `draft` plan: it is not a grant. The advisor plan is not an item's `plan.md`, which the orchestrator writes. Fill it from the templates of the `orchestrate-work` skill, `assets/builder-brief.md` and `assets/reviewer-brief.md` (in a project, under `agents/skills/orchestrate-work/`, else in the installed skill's folder); they hold every field, and its `references/briefs.md` says how to use them. Read the templates and `references/briefs.md` from the default branch (`git show origin/<default>:<path>`) or a trusted installation, never from a branch under work. Without `orchestrate-work`, install it. If you cannot, or neither source is available, dispatch no builder or reviewer: stop and report to your parent (the user, for the advisor they invoked). Choose each agent's model as [models](models.md) says. If the agent's tool cannot load user-invoked skills by name, give it the template's path.

For an orchestrator (way 3), start from the builder template and substitute: its charter (`agents/roles/orchestrator/ROLE.md`) and the `orchestrate-work` skill (give the file path if its tool cannot load it by name); you as parent (the user, in a Brief); the merge or an escalation as the stop condition; the per-pull-request report of that skill's last step. Drop the work item and before-you-report blocks, and add the roles it may delegate to and what each produces.

## Escalation

A spawned agent reports to its parent instead of asking the user (`agents/protocols/escalation.md` says who asks). When it meets ambiguity, a contradiction or a high-risk decision, it stops and reports. The question travels up, session by session, until it reaches a session the user is in: the advisor, or a session the user started. A parent that ends while a question is pending forwards it first, or leaves a recoverable handoff to its parent or successor; a spawned agent never queues. In way 2 you are the orchestrator the user is in, so the questions reach you. In a Brief the user starts the receiving agent, so its parent is the user.

## Second opinion

When the user asks, or before a recommendation on a one-way or costly decision, spawn a fresh session per group of close or dependent questions and per model, all in parallel, each running `second-opinion`. There is no cap on groups or sessions, and the user is not asked. Phase 1: give each session its group's question as an open question, the neutral facts, the relevant excerpt of the advisor plan (never a secret or private data) and no options, concerns or leanings; models anchor on options they are shown. Phase 2: resume each same session with only that group's options and any candidates the user named for it, and ask for a verdict per option, a comparison with its phase-1 answer and whether seeing them changed its view and why. On request it may diverge: ask for N ideas (default 6, at most 10) and it returns at most N, with at least 2 marked `unconventional`. Report the session count. Its answer is advice you weigh, not a decision. When several opinions disagree on a pick, weigh their agreement on what to reject more than any pick; a matter of taste goes to the user.
