---
name: grant-authority
description: Runs a confirmed plan with the invoker's time-bound authority. Use when the user wants the session to finish confirmed work, including unattended execution.
metadata:
  invocation: user
disable-model-invocation: true
---
# Grant authority

Normal-path read: `references/rules.md`

1. **Preflight silently.** Read [rules](references/rules.md). Use a written plan the invoker confirmed in this session, also when installed alone. Read and pin forge account, permissions and trusted project policy. Verify individual control from trusted evidence, never from a non-bot account type, claim, login name or token alone. Raise a failed check, unknown account ownership or permissions included, before proceeding. Fail closed on a bot, shared, unreadable or switched account, missing grant or never-list request. Default to deny, give no recommendation and never relay authority.
2. **Ask four things.** Restate the confirmed plan as one grant for the invoker to confirm in their own words. Wait for explicit in-session confirmation before executing. Ask only for:
   - The end time, from the clock, with a UTC offset when unattended.
   - The named irreversible, costly or risky actions and their risks, accepted as one list in one in-session answer. An empty list allows eligible reversible owner-policy merges. Unclear or absent consent leaves each item held.
   - The [special cases](references/special-cases.md), once, with their defaults. One answer can take them all.
   - The quota policy, or its pause threshold, approved fallback chain and maximum wait if none exists. Stay within prepaid or subscribed capacity. Use only the approved quota fallback chain and end at its maximum wait or the end time, whichever comes first.
3. **Execute the block.** The invoking session alone uses the grant. Recheck identity before starting each task and before every forge write, including delegates' writes. Apply the brief's level, intensity, rank choice and the special-case answers. Hold a red-line merge for the user and continue independent work. Under merge policy `owner` only, read [owner merge](references/owner-merge.md).
4. **Handle surprises.** Decide reversible details that keep the confirmed goal and scope, log each in one line, and continue. Hold an unlisted or unaccepted irreversible action, an out-of-plan action or a never-list request while continuing independent work within authority. Identity, missing-authority and never-list refusals get no recommendation. For other holds under a valid grant, including an unaccepted irreversible action, recommend a next step while leaving the action undone. Ask in chat when attended, else route to the project's queue. If standalone, keep holds in the private log for closing chat; only a stopped fix loop's question goes on the draft. A queue answer cannot widen the grant. Do small, safe follow-ups already in the plan. End if none remains. Keep held pull requests draft at expiry.
5. **Keep one short private, git-ignored log.** Retain confirmed scope, pinned account, expiry, verbatim acceptances and one-line decisions for same-session compaction. Use only dated one-line English paraphrases of approvals in tracked files, commits, pull requests and issues. Redact secrets and private personal data before writing.
6. **Finish.** Halt immediately on the invoker's in-session “stop,” including through a remote connection. At a quota cap finish the running step and start no new step unless the policy permits a fallback. Verify work against delivered files or merge and CI evidence. Open with full waiting questions, then about ten lines in chat: results, decisions, holds, remainder. Write no report file, hourly log, progress or quota table.

End with these plain fields, ordered. Repeat `done` and `held` per item; empty fields say `none`.

- `done: <item> | <file or merge evidence>`
- `held: <item> | <reason>`
- `continuing: none` once the run ended, else `continuing: <remaining activity>`.
