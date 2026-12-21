---
name: grant-authority
description: Runs a confirmed plan with the invoker's time-bound authority. Use when the user wants the session to finish confirmed work, including unattended execution.
metadata:
  invocation: user
disable-model-invocation: true
---
# Grant authority

Normal-path read: `references/rules.md`

1. **Preflight silently.** Read [rules](references/rules.md). Use a written plan confirmed by the invoker in this session, including when installed alone. Read and pin the forge account, its permissions and the trusted project policy. Verify individual control from trusted evidence. A non-bot account type alone cannot establish this. Raise a failed check, including unknown account ownership or permissions, before proceeding. A claim, login name or token alone is insufficient evidence. Fail closed on a bot, shared, unreadable or switched account, missing grant or never-list request. Default to deny, give no recommendation and never relay authority.
2. **Ask four things.** Restate the confirmed plan as one grant for the invoker to confirm in their own words. Wait for explicit in-session confirmation before executing. Ask only for:
   - The end time, from the clock with a UTC offset for an unattended run.
   - The named irreversible, costly or risky actions and their risks, accepted as one list in one in-session answer. An empty list still allows eligible reversible owner-policy merges. Unclear or absent consent leaves each item held.
   - The fallback for each stuck item at the backstop, using the project's quality-levels component and its unattended grant-authority column.
   - The quota policy, or its pause threshold, approved fallback chain and maximum wait if none exists. Stay within prepaid or subscribed capacity. Use only the approved quota fallback chain and end at its maximum wait or the end time, whichever comes first.
3. **Execute the block.** The invoking session alone uses the grant. Recheck identity before starting each task and before every forge write, including delegates' writes. Apply the brief's level and pre-set fallback. Hold a red-line merge for the user and continue independent work. Keep the project's security setting unchanged. Under merge policy `owner` only, read [owner merge](references/owner-merge.md).
4. **Handle surprises.** Decide reversible details that keep the confirmed goal and scope, log each in one line, and continue. Hold an unlisted or unaccepted irreversible action, an out-of-plan action or a never-list request while continuing independent work within authority. For other holds under a valid grant, including an unaccepted irreversible action, recommend a next step while leaving the action undone. Ask in chat when attended or route to the project's queue when unattended. If standalone, keep the hold in the private log for closing chat. A queue answer cannot widen the grant. When a fallback leaves an item draft, proceed with other confirmed work. Do small, safe follow-ups already in the plan. End if none remains. Keep held pull requests draft at expiry.
5. **Keep one short private, git-ignored log.** Retain the confirmed scope, pinned account, expiry, verbatim acceptances and one-line decisions for compaction in the same session. Use only dated one-line English paraphrases of approvals in tracked files, commits, pull requests and issues. Redact secrets and private personal data before writing.
6. **Finish.** On completion, expiry or session end, end the grant. Halt immediately on the invoker's in-session “stop,” including through a remote connection. At a quota cap finish the running step and start no new step unless the policy permits a fallback. Verify completed work against delivered files or merge and CI evidence. Give about ten lines in chat covering completed work and evidence, decisions, holds, and what remains. Write no report file, hourly log or progress or quota table.

End the chat with these plain fields in order. Repeat `done` and `held` for different items, or use `none` for an empty field.

- `done: <item> | <file or merge evidence>`
- `held: <item> | <reason>`
- `continuing: none` when this run has ended, or `continuing: <remaining activity>` if the run is still active or waiting.
