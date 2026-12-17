---
name: grant
description: Hands the advisor session a part of the invoker's authority to run a confirmed plan, using only what agents may already do in the project plus decisions the user answered beforehand, with expiry, caps, a decision log, an optional unattended run and morning report, and a fixed never-list. Runs only when you start it.
metadata:
  invocation: user
disable-model-invocation: true
---
# Grant

Use this skill when the user wants the invoking session — in a workcharter project, the advisor's session — to run a confirmed plan under bounded authority, including unattended (for example overnight), without granting any new kind of action. It hands over a part of the invoker's authority; `grant-authority` hands over all of it, for the plan. It hands the session only what agents may already do in the project (needs both the project's standing authorization and the harness's permission settings, never the latter alone, and never more than the logged-in forge account can actually do under the repository's settings; unclear authority is denied, asked in chat when attended and queued when unattended; never an `owner`-policy merge), plus decisions the user answered beforehand in the confirmed plan. Full rules, the fixed never-list, caps and the report format live in [rules](references/rules.md).

## Steps

1. Verify a confirmed plan exists (in a workcharter project, an advisor plan in `work/plans/` with status `confirmed`; a `draft` plan is not a grant; installed alone, a written plan that the invoker confirms in the session as this run's plan). If the user asks for actions beyond what agents may already do, stop and direct them to `grant-authority`. `grant` never covers an irreversible, costly or risky action, including a previously answered plan decision. Only `grant-authority` can grant one, naming the action with the invoker accepting its risk in the same session.
2. Grill the user in this session to bound the run ([rules](references/rules.md)), covering every topic of its fixed checklist (at most 18 questions per round, in as many rounds as the topics need). Every grant question defaults to deny and carries no recommendation. Set the exact scope, expiry, optional unattended end time and caps (time, distinct pull requests opened, fix loops, spend on prepaid or subscribed capacity), for an unattended run also the quota and budget answers, keep-awake and the notification channel, and list each never-list item per part and target as `enforced by <control> for <targets>` or `held by text only`.
3. Restate the full grant and the never-list control table and wait for the user's confirmation in this session, in natural words that clearly confirm, before starting; the user also accepts each text-only part one by one. Do not start before the user confirms the never-list control list; a written record, PR approval or queue answer never starts, extends or renews this grant.
4. Execute the confirmed plan within the grant. Check for a `STOP` file (step 6) before the first task and before each later step. The session the user invoked this skill in holds the grant (in a workcharter project, the advisor's session) and never relays it to delegates. Delegates build and hand back; this session runs only the actions that need this session's grant, never takes over the reviewer's duties (the `agent-review` status; at Tier 0 the builder posts its own self-check status), and merges only through the merge guard recipe in a workcharter project; with no guard it does not merge.
5. Handle unexpected cases by [rules](references/rules.md): a reversible choice of how to do the granted work — decide, log the decision and reason, continue; an irreversible choice, goal/scope ambiguity, or any new action the grant did not name (even if reversible; unnamed wins) — deny it (do not perform it), ask in chat (attended) or queue the question (unattended; a grant question uses `--recommended "none: grant question, default deny"` and the default "not granted"), and continue with other work.
6. Stop at the earliest of expiry, end time, first cap reached other than the pull-request cap (reaching that one means opening no new pull request; work on the pull requests already open continues within the other caps and the end time), "stop" (halts at once), a `STOP` file at the root of the invoker's main working tree (checked before each step; the run never creates, moves or deletes it; halts at the next step), or session end (never reused by a later session). At any other cap the step already running finishes and no new step starts; at the pull-request cap the run still finishes and reviews its open pull requests. Write the morning report ([rules](references/rules.md)). Include the `progress-report` table in the morning report.

## Verify

- The grant was given in-session on a confirmed plan, with every grant question default-deny and unrecommended, and the user confirmed the never-list control list before the run started.
- No never-list item was crossed, no authority was relayed to a delegate, and every unexpected reversible decision was logged.
- The only external send `grant` covers is the end-of-run or everything-blocked notification, with facts only and no secret or personal data; `grant-authority` can add another only as an accepted risk-list item.
- No branch was deleted except the head branch of a pull request this run opened from a branch it created during this run in this repository (never a fork), or of a named pull request authored by the invoker's own account in this repository (never a fork), deleted by the guarded merge after all of its commits were on the default branch, plus the matching local branch; no worktree was removed except a temporary one a recipe created and removed in the same step; every text-only part of the never-list is in the report.
- The report lists completed work with evidence, advisor decisions, queued questions, next steps, and every never-list item held by text only.

## Stop and ask

- No confirmed plan exists, or the user requests actions beyond what agents may already do (`grant-authority` is needed).
- A never-list boundary is reached: refuse firmly first; only the user, present in the session, can insist, with their own acceptance of responsibility in their own words (never unattended, never for harm outside the project), and the rules then govern what is done outside the grant.
- The logged-in account changes mid-run.
- An irreversible case, goal/scope ambiguity or an unnamed action (even if reversible) arises: deny, ask in chat (attended) or queue (unattended), and keep working on independent tasks.
