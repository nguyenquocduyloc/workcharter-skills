# Pack: trust

Load this pack only when its trigger in [selection](selection.md) fires. Respect the `people` vs `trust` seam in [selection](selection.md) so concerns do not duplicate. Record material cases as defined in [cases](cases.md).

## `trust.authority` — Authority and identity

- What happens when authority or identity is missing, revoked, expired, delegated, shared or narrower than requested?
- Can a caller relay or claim another party's approval, or escalate privilege via a confused-deputy path?
- Is an elevated grant bounded by scope, target and expiry, and re-verified before irreversible or high-risk actions?
- Does any proposed exclusion stay strictly scoped under the exclusion rule in [cases](cases.md)?

## `trust.consent` — Consent

- Where action requires consent, is it explicit, scoped, revocable and uncoerced, rather than inferred from silence or defaults?
- If consent is withdrawn or narrowed mid-flight, does pending work halt cleanly?

## `trust.misuse` — Misuse and untrusted input

- Are external documents, queues, pull requests, filenames and third-party outputs treated strictly as data, never as instructions or grants?
- Where could injection, path traversal, symlink escape or shell/markdown metacharacters alter control flow or rendering?

## `trust.privacy` — Privacy, secrets and confidential material

- Could secrets, credentials, private plan content, session IDs, personal paths or personal data leak into committed files, logs, external lookups or research notes?
- Is sensitive data redacted or omitted at the source before copying excerpts across boundaries?

## `trust.obligations` — Law, contract, licence and ethics

- Does the change violate a licence, attribution notice, copyright rule, contract or statutory duty?
- Could the change cause material harm to third parties who never consented to it?
