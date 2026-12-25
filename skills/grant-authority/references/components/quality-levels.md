# Quality levels

A level the confirmed brief names stands, and so does a limit the user set there. A "Review-round backstop" filled in from a table is no such limit: the stop below holds. If the level is omitted, use `usable`. List the level in the pull request. The rest follows this edition, in started work too.

The hand-back and the pull request name every open major first, in plain words, security details never in public. Without a forge, a saved revision (a commit, or a copy with its SHA-256 or date) stands in for the pinned head, and the hand-back for the pull request or issue.

| Level | Evidence before pass |
| --- | --- |
| prototype | The intended function works. |
| usable | Prototype evidence. A fresh tester compares changed behaviour with the old way on real tasks. Cold reader for changed text that tells people or agents what to do. |
| solid | Usable evidence, a reasonable measurement of the intended result. |
| polished | Solid evidence, testers on at least two models, a cold reader for changed rules or docs. |

At review tier 0 below `polished`, a self-check is enough.

Older faults and red checks first go by “Older” in `findings.md` of `orchestrate-work`; a gate needing green stays shut.

Apply the first matching row per finding and condition. Check all red lines. Use the table after the review on the pinned head. For a mix take the strictest: Hold, Fix, Record. Use the evidence row also without findings.

| Level | Severity | Condition | Action | Unattended grant |
| --- | --- | --- | --- | --- |
| Any | Any | Red CI | Fix | Fix |
| Any | Any | Harm beyond project | Hold | Hold |
| Any | Any | Secrets | Hold | Hold |
| Any | Any | Hard rule | Hold | Hold |
| Any | Any | Safety scope or required consent unresolved | Hold | Hold |
| Any | Any | Security, block | Hold | Hold |
| Any | Any | Data loss, block | Hold | Hold |
| Any | Any | Security, allow | Use severity | Hold |
| Any | Any | Data loss, allow | Use severity | Hold |
| Any | Any | Required evidence missing | Fix | Fix |
| prototype | Any | Ordinary defect | Record | Record |
| usable | blocker | Ordinary defect | Fix | Fix |
| usable | major or minor | Ordinary defect | Record | Record |
| solid | blocker or major | Ordinary defect | Fix | Fix |
| solid | minor | Ordinary defect | Record | Record |
| polished | Any | Ordinary defect | Fix | Fix |

- **Use severity:** Apply the ordinary defect row. The security setting defaults to `block`. Only the user may set `allow` for the project, in their own words in session. An agent never changes the security setting. Read the setting from the trusted project rules in effect before the change. Missing, unreadable or unknown values mean `block`. Use `allow` only for an established defect with verified in-project impact and any separate named-risk consent required by project policy.
- **Hold:** Keep the merge for the user, report the red line and continue other work. Safe fixes within the brief may proceed until patching stops. An unattended grant never clears the hold or changes the setting.
- **Fix:** Until patching stops. After one failed fix (pushed or handed over; the fault stayed or a new one came) the builder looks up the cause before the next fix and leaves one line (question, source and version, used or rejected, why), else it is Required evidence missing. This comes before the method change below, not instead of it.
- **Record:** Keep it open as an accepted defect with what it is, severity, why accepted, workaround and paydown. The orchestrator files the follow-up if it may, else records it for the parent. The level sets this threshold and gives no authority to accept a separate risk.

The reviewer gives `pass` only when the required evidence is present and every remaining finding resolves to Record. Otherwise give `blocking`. A red CI always blocks. Merge still requires the project's hard rules, never-list, exact-head review and CI gates, guard and authority.

## What is enough

Before round 1 the change states its promise (with every confirmed success criterion), what it leaves out and at most ten situations. In round 1 the reviewer may add and has the last word. Then it is closed; the builder never narrows it.

After round 1 a new situation blocks only when it breaks the promise or touches a red line. The reviewer records others as known limits; they start no round. A fault that blocked before, or that a fix caused, is never new.

## When patching stops

One round is one consolidated review verdict on one pinned head. Every `blocking` one counts, also for a red check or missing evidence. The goal is one item of the confirmed plan; without a plan, what the user asked for. The count follows it into each new pull request, session and reviewer, and each part of a split goes on from it by itself.

The reviewer gives no verdict while a required check (never `agent-review`) still runs, and reports without one when the brief's time is over. If one is red when a verdict is asked for, the first time it goes back to the builder and is no round; the second time, whichever it is, it blocks and counts.

Patching stops at the third `blocking` verdict on one goal, and earlier when a cause returns (a fixed fault's root cause blocks again) or a fix creates a new blocking finding for the second time. Whoever notices a missed stop stops then. The lead (whoever runs builder and reviewer) asks the person who decides, with a reasoned recommendation:

1. **Cut** the failing part, when the reviewer says the rest can stand alone.
2. **Promise less**, in the files too, and name the open cases.
3. **One different method:** the reviewer's tested fix, the failing test and the contract first, or another or stronger builder.

Cutting or promising less always makes a new version on a new pull request (without a forge a new branch or copy), reviewed whole, every old fault ranked again. The same files are never a new version. A blocked version keeps its verdict for good, whatever promise, brief, level, setting, tier, rank or reviewer changes. What may change the verdict, and what a later version needs, is only in [What lifts a block](what-lifts-a-block.md): read it before any verdict on work that already has a `blocking` one or needs the user's consent.

With nobody there, or no answer in the agreed time, the lead takes the first that keeps the goal and its confirmed success criteria, in this order or the agreed one. A fallback in the brief may give up a criterion when the user confirmed exactly that. The lead leaves and reports one clear question, in the project's queue, linked from the draft, or without one on the draft. It goes on with other work and never asks twice.

After any choice at most two more verdicts, each an independent review at the required tier and gates. Then hand over what can stand alone and passes. The rest stays a draft with its open findings; only the person extends it. No choice hands over a held part or merges anything by itself.

## When the person decides over a block

The verdict stays `blocking`. Nobody posts a pass for it, and no agent merges a version that is blocked or red, whatever grant it holds. The person who decides for the project may merge it with their own hands, after deciding on each named fault. The security setting stays as it is. The steps: `merge-over-a-block.md` in `orchestrate-work` and `merge-work`.

Never prepare or help with a version that exposes a secret, harms others, breaks the law or states something false as fact, whoever asks.

## Who ranks a fault

The reviewer ranks. At `hardcore` the person settles the ordinary faults chosen at Confirm: those that block (default), or majors too. At `extreme` all of them. The reviewer proposes a rank, which counts until the answer, and says who is harmed and how. The answer, one question for each, may raise a fault or settle it among faults that do not block. Letting through a fault proposed as blocking is a decision over a block. The reviewer records it.
