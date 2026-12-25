---
name: review-security
description: Reviews a change for security and privacy risk and writes security-review.md with findings ranked by severity. Use when a brief's Security review section says required, when the review tier is 2, or when asked for a security review of a diff or work item.
metadata:
  requires: work-tracker
compatibility: Requires a project generated from workcharter, including its work/ tracker, tools/ and agents/ files. See https://github.com/nguyenquocduyloc/workcharter.
---
# Review security

Normal-path read: `references/components/quality-levels.md`

**Role:** reviewer. This skill is the security lens: the same fresh session that reviews the item applies it, independent of the builder. The reviewer's `ROLE.md` holds when you apply it and what you must never do (paste a secret, above all). Follow both.

Use this for changes that add inputs, trust boundaries, secrets, dependencies, permissions or user-facing surface. It is a focused review, not a substitute for the repo's tests.

1. Read the brief and the diff. Map what the change adds or alters: inputs, data flows, trust boundaries, secrets, dependencies, permissions and error paths (following `agents/skills/case-breakdown/references/lens-trust.md` and every method it triggers; see `agents/skills/case-breakdown/references/method-refute-or-promote.md` for static proofs and unresolved safety or data-loss holds).
2. Compare against the threat model in `docs/security/`. If the change adds surface the model does not cover, update the model. If `docs/security/` does not exist (the `security` module was cut), skip this step and say so in `security-review.md`.
3. Look for the common failures:
   - untrusted input reaching a shell, query, path or template;
   - secrets in code, logs, fixtures or error messages;
   - missing authorization, not just missing authentication;
   - unsafe defaults, permissive CORS or broad tokens;
   - dependencies with known vulnerabilities or unexpected install scripts, or a new package that is not in the registry or not the intended name (typosquatting, a hallucinated package);
   - personal data collected, logged or kept without a reason.
4. Create `security-review.md` with `python3 tools/item_file.py <id> security-review`, then fill it: findings ranked blocker, major or minor under the severity scale in `review-work`, each with impact, evidence and a recommended fix. If the file already exists (the item came back for a second look), add a dated section to it: the tool will not overwrite it.
5. If a finding needs the human (disclosure, spend, a decision over a block), raise it as `agents/protocols/escalation.md` says, with a recommendation and the cost of guessing wrong. Name who is harmed, how and how likely. A decision over a block changes no verdict: see “When the person decides over a block” in the file step 6 links.
6. Report; do not fix. The reviewer applies the [quality-level decision table](references/components/quality-levels.md).

## Verify

- The review names the change and the surfaces it adds.
- Every finding has impact, evidence and a fix; secrets are described by location, never by value.
- The threat model is current, the update is listed, or the review says `docs/security/` is absent.
- The human, not you, owns any accepted risk.

## Stop and ask

- The quality-level decision table calls for a hold.
- A finding needs disclosure or the human's decision.
- The change needs production access or spend to verify, or you cannot tell whether the behavior is intended.
