# Lens: trust — Security and trust

Load only when triggered in [selection](selection.md). Respect the `people` vs `trust` seam. Record cases per [cases](cases.md).
Triggers: [stride-trust-boundary](method-stride-trust-boundary.md), [adversarial-inputs](method-adversarial-inputs.md), [trusted-branch-reading](method-trusted-branch-reading.md).

## Plan-time cases

- `trust.authority`: missing/revoked/expired/shared authority, confused-deputy relay, bounded grants, scoped exclusions per [cases](cases.md).
- `trust.consent`: explicit, scoped, revocable, uncoerced consent; clean halt if withdrawn mid-flight.
- `trust.misuse`: untrusted inputs (PRs, queues, filenames, external text) treated strictly as data; injection, path traversal, symlink escape, markdown/shell metacharacters.
- `trust.privacy`: secrets, credentials, private plan content, session IDs, personal paths/data kept out of committed files, logs, lookups, and notes.
- `trust.obligations`: licence, attribution, copyright, contract, statutory duty, or unconsented third-party harm.

## Builder self-check

- Grep diff for secrets, personal paths, private quotes, and tool/model names where forbidden; verify untrusted inputs stay data.
- Verify elevated or destructive actions enforce trusted checks and fail closed.

## Reviewer verification

- Apply `agents/skills/review-security/SKILL.md` only at Tier 2 or when the brief marks Security review `required` (standalone fallback when that skill is absent: map new inputs, trust boundaries, secrets, authorization, and dependencies; inspect error paths for leaks); at other tiers when not required, run Mechanical checks below without the formal security pass.
- Hold approval on any unresolved credible safety or data-loss concern even when a runnable exploit is unsafe; name secrets by location only.

## Mechanical checks

- Run [stride-trust-boundary](method-stride-trust-boundary.md) (threat model first) and [adversarial-inputs](method-adversarial-inputs.md) on graders, parsers, validators, path matchers, untrusted-input handlers, CI, and shells.
- For widened file reads or snapshots, probe in a disposable tree with a symlink to a harmless file outside that tree. Record whether the tool follows the link or reads outside the intended tree.
- Run [trusted-branch-reading](method-trusted-branch-reading.md) on governance/instruction files read during review or merge.
