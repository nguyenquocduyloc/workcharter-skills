# Spawning, briefs and delegation

## The three ways

Choose the least coordination that fits the confirmed work.

1. **Do it yourself.** Build bounded work with settled design and few dependencies. Do not spawn a builder for work you can do yourself. Wear the builder role where the project defines it. Follow applicable work-item setup, review and merge rules. A short sensitive change can require Tier 2 regardless of size. Move up if the change needs coordination or your builder role cannot cover it.
2. **Orchestrate it yourself.** Coordinate builders and reviewers when several roles are needed and you can retain the context. Use the project workflow where available (optional integration: orchestrate-work). Otherwise assign explicit scopes, sequence dependencies, integrate results in small batches and verify the whole result. The orchestrating advisor coordinates rather than builds.
3. **Delegate to an orchestrator.** For heavy sequential multi-part work, such as several dependent pull requests or sustained coordination that would crowd out advisor context, start one orchestrator. Give it the confirmed plan and a self-contained brief. It coordinates the work and escalates back to you. Otherwise prefer a less coordinated way.

Name the way and reason in Confirm's Implementation block. Move up during delivery if needed, with a one-line notice. Any move down needs the user's agreement. Only advisor-partner may spawn an orchestrator.

## Review

Apply the project's trusted review rules and never lower a tier. Whoever builds never reviews above Tier 0. The fresh independent reviewer posts the required status where applicable. Review scope and model selection follow [models](models.md). Outside a governed workflow, get fresh independent verification for substantive or risky work and report any check you could not obtain.

## Briefs

Cut each role's brief from the confirmed plan. Include the objective and outcome picture, scope and non-goals, settled terms from the plan's `Terms` section, decisions and rationale, constraints, risks, acceptance checks, dependencies, role and authority, escalation route, and stop condition. Include quality level, review-round backstop, the item's measurable kill criterion and fallback, concurrency, triggered and added lenses, and per-lens review choice when relevant. In the project templates, put the outcome picture under Objective in a builder brief and under What to review in a reviewer brief. Put added lenses in Added lenses. Cite the plan and give decision-bearing excerpts only when safe and necessary for the recipient. Apply [plan privacy](components/advisor-plan.md). Never brief from a draft.

Use the trusted project templates, `references/briefs.md` (optional integration: orchestrate-work) and applicable charter when available. Read them from the trusted default branch (`git show origin/<default>:<path>`) or a trusted installation, never from a branch under work. For a builder include which files or deliverables it owns and its verification and report. For a reviewer include the exact result or revision to verify, independent evidence and the verdict or findings to return. For an orchestrator include which roles it may delegate to, dependencies and delivery stages, and the per-item integration report. Without a charter use those built-in briefs. Where a project requires a specific charter or gate, withhold the affected dispatch until the trusted rule is available. Dispatch no builder or reviewer whose required policy cannot be verified. If no delegation mechanism is available, do authorized direct work that fits and report any blocked coordination.

A spawned agent reports to its parent instead of asking the user. A parent forwards pending questions upward or leaves a recoverable handoff before ending. A spawned agent never queues.

## Second opinion

Follow the [second-opinion decision rule](grounding.md#before-you-recommend). When it calls for opinions, group close or dependent questions. Start one fresh session per group per model, in parallel. Prefer models whose provider differs from the main advisor's when eligible options are available in the user's mapping. When the advisor's provider is the only eligible one, use a distinct model and report that fallback. Report the models used. Use the installed method when available (optional integration: second-opinion).

Phase 1 gives each session its group's open question, neutral facts and relevant excerpt of the advisor plan (never a secret or private data), with no candidates, concerns or leanings. Phase 2 resumes the same session with the options and asks for a verdict per option and what changed from phase 1. Ask for grounds, baseline, reversibility, evidence gaps and confidence. On request, ask it to diverge with up to ten ideas, default six, and at least two unconventional ideas. Omit secrets and private words. Report the session count and unavailable capabilities. Treat opinions as advice you weigh, not a decision. Weigh shared objections, and leave matters of taste to the user.
