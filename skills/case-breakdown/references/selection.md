# Lens selection, seams, and disposition

Read this file alone to decide which lenses apply. Never open a lens or method file just to learn whether it applies. **Split** is an exit gate checked at Confirm, not a row area. For the row contract, statuses, risk, coverage, keyed notes, freeze rules, split gate and measurement, see [cases](cases.md).

## Core areas (investigated every run)

Every area keeps a stable slug for measurement:

- `fidelity`: decisions, non-goals, unsupported additions, silent narrowing or widening.
- `outcome`: could every rule be met while the result fails its purpose or loses its benefit or advantage, and how would we know.
- `people`: who acts, receives, depends on or bears the result, and the worst plausible loss.
- `assumptions`: completeness, feasibility, load-bearing assumptions.
- `consistency`: the same rule, figure or term in several places, versions or consumers, plus a deterministic search for retired terms when a term or rule changed.

## Core and lens seams

Give each seam one line so it does not produce duplicate rows:

- `assumptions` vs `evidence`: `assumptions` checks what the plan takes for granted; `evidence` checks support, provenance, quality, bias and gameability of claims, data and metrics.
- `people` vs `trust`: `people` identifies who acts, receives, depends on or bears the worst plausible loss; `trust` checks authority, identity, consent, untrusted input, privacy or secrets, and legal, contractual, licensing or ethical obligations.
- `tests` vs `rules`: `rules` checks rule logic, boundaries and checker specifications; `tests` checks test oracles, fail-on-base behavior, mutation survival and grader fidelity.
- `engineering` vs `operations`: `engineering` checks structure, duplication, maintainability and developer experience; `operations` checks external dependencies, timing, performance, cost, compatibility, irreversibility and recovery.

## Lens trigger index

Each case-breakdown run, builder self-review, and review sweeps every lens's observable trigger once, before its passes, never by project label. There is no cap on lenses (never cap triggered or owner-added lenses), and an applicable lens is never skipped for budget. Load only the lens files whose trigger fires or that the owner adds in the plan, and load `method-*.md` files only when a triggered or owner-added lens or review step triggers them.

Every triggered lens applies unless removed by the owner at planning (Confirm) with a risk acceptance recorded in the plan (naming the lens, the risk accepted, and the date, below):

- At planning (Confirm), the owner may remove a triggered lens only with a risk acceptance recorded in the plan that names the lens, the risk accepted, and the date. Removal takes effect prospectively from that decision onward.
- A lens the owner adds in the plan applies like a triggered lens (carried in briefs and loaded across case-breakdown, builder self-review, and review), with its own disposition recorded as `added by owner (<plan reference>)`.
- The five core areas (core lenses) can never be removed by risk acceptance and are never skipped for any reason.
- At Tier 2, or when the brief's Security review line is `required`, the security pass in the [trust lens](lens-trust.md#reviewer-verification) and the `trust` lens can never be removed by risk acceptance and are never skipped for any reason.
- Only the owner removes a lens, and only through the plan.
- An agent never removes or skips a triggered lens, for budget or any other reason.
- A removal covers only the change the risk acceptance describes; if later work triggers the lens on code the acceptance does not cover, the lens applies unless the owner extends the acceptance in the plan.
- A brief carries any removed lenses and the reference to the plan's risk acceptance.
- When the owner removes a triggered lens at Confirm after pre-Confirm investigation has already run, reconcile the pre-Confirm table before freezing it: replace only the affected lens's disposition with `removed by owner risk acceptance (<plan reference>)`, repeat the cross-lens interaction check across the remaining non-removed lenses, keep any cases already discovered, and keep all blocking and split exit gates intact.
- After that decision, any subsequent case-breakdown run, builder self-review, and review skip a permitted removed lens (never loading its file) and record it in their per-lens dispositions as `removed by owner risk acceptance (<plan reference>)`, not as not triggered or not applicable.

Each indented route triggers the lens it is listed under and supplements the routes in that lens file.

- `rules` ([lens-rules](lens-rules.md)): triggers when the change adds or modifies rules, precedence, interacting pairs, thresholds, limits or counts, boundaries, state machines, or any checker, rubric or validator.
  - Route additions or edits to rule, policy, or permission text and changes to branching conditions or multi-step handoffs in charters, skills, or workflows through [scenario-tracing](method-scenario-tracing.md).
  - Route edits to agent instruction files, skills, ADRs, workflow policies, or template rule text through [rule-consistency-audit](method-rule-consistency-audit.md).
- `tests` ([lens-tests](lens-tests.md)): triggers when the change adds or modifies tests, fixtures, graders or assertions, or alters executable code or testable rules. For docs-only changes and projects with no test suite, mutation and property tests are not loaded, so they can never block one.
  - Route new or changed test checks through [mutation](method-mutation.md) when the mutation trigger fires.
  - Route added or changed fixtures, examples, or evaluation cases with expected verdicts to the [tests mechanical checks](lens-tests.md#mechanical-checks).
- `trust` ([lens-trust](lens-trust.md)): always triggers at Tier 2 or when the brief's Security review line is `required`, and whenever the change touches identity, authority or delegation, consent, graders, parsers, validators, path matchers, or untrusted-input/misuse surfaces (routing them through threat modeling and `adversarial-inputs`), secrets, privacy or confidential material, or legal, contractual, licensing or ethical obligations.
  - Route added or changed text matchers through [adversarial-inputs](method-adversarial-inputs.md).
  - Route widened file reads or snapshots to the [trust mechanical checks](lens-trust.md#mechanical-checks).
- `evidence` ([lens-evidence](lens-evidence.md)): triggers when the change makes factual claims, relies on measurements, metrics, scores or data pipelines, requires provenance or reconciliation, or defines targets that could be gamed.
- `use` ([lens-use](lens-use.md)): triggers when the change produces human-facing artifacts, docs, messages, workflows or interfaces, or affects comprehension, accessibility or exclusion (including people affected who never interact with the result).
- `engineering` ([lens-engineering](lens-engineering.md)): triggers when the change adds or restructures code, templates, configuration, scripts or developer workflows, affecting modularity, duplication, ease of future change, or developer experience (running, debugging, setup).
- `operations` ([lens-operations](lens-operations.md)): triggers when the change depends on external services, tools, people or quotas, involves timing, ordering, concurrency or staleness, affects performance, cost, latency or resource use, changes compatibility with existing consumers, includes irreversible steps, or needs detection, audit trails or recovery.

## Review methods

Use the [quality-level decision table](components/quality-levels.md) to select [tester](method-tester.md) and [cold-reader](method-cold-reader.md). Also run the cold reader when the project's review policy or same-model Tier 2 rule requires it. Before the first review, the reviewer coordinates the methods. At Tier 0, where only `polished` asks for them, the builder or orchestrator coordinates them before finishing.

## Disposition record and interaction check

Record one line per lens above the case table using one of five dispositions:

- `selected (<CB-xx>, ...)`: naming the case IDs it produced.
- `examined, no material case`: trigger fired and the lens was read, with no blocker or major case found.
- `not applicable — <absent trigger>`: naming the observable trigger that is absent.
- `added by owner (<plan reference>)`: trigger was absent, and the owner added the lens in the plan; it applies like a triggered lens.
- `removed by owner risk acceptance (<plan reference>)`: trigger fired, and the owner removed the lens at planning with a recorded risk acceptance; it is not recorded as not triggered or not applicable.

End every case-breakdown run with one cross-lens interaction check on the most consequential outcome: when two or more lenses are selected, combine two selected lenses (the pair most likely to produce the most consequential outcome); when a single lens is selected, combine it with a core area; when none is selected, record that no lens was selected.
