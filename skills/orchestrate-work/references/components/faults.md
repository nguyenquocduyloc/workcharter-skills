---
when: A check or a review found something, a fix did not hold, or a second review still finds a real fault
checked: 2026-12-25
---
# Faults

## Does it have to be fixed?

| What was found | Then |
|---|---|
| It breaks one of the project's limits: data lost, a secret or a security hole, more than the user allowed, a check that never ran reported as done | Do not merge it. [Merge](merge.md) says what the user can decide |
| What was asked for is missing or wrong, or something that worked is broken | Fix it. If the user would rather merge with it, see [merge](merge.md) |
| It works but is fragile, unclear or could be nicer | One line in the report, no fix needed |
| Paperwork or old evidence is missing | The reviewer fills it in. No fault |
| It was there before the change | Tell the user. Fix it only when the change makes it worse or easier to reach. A secret or a serious hole does not wait: tell them at once, also when this change is fine. A secret has to be replaced; do not rewrite history unasked |
| The wording can be misread | A fault only when an ordinary reading leads somebody to break a limit |

**The user chose a level?** It moves only the line between "fix" and "note":
- `prototype`: the main thing has to work, the rest is noted;
- `usable`: the table above, also when nobody chose. Somebody tries the result by hand only when no test can show it, such as a page or a guide;
- `solid`: fragile things are fixed too, and somebody tries the result on a real task beside the old way;
- `polished`: remarks are fixed too, and two different models try it.

No level relaxes a limit.

## Who decides
- The reviewer says how serious a fault is, for whom, and how to see it happen.
- The builder may answer with evidence. Whoever leads passes both on, and does not lower a fault or leave it out. While it stays open, do not merge: a fresh session looks at that one question, or the user decides. Only the reviewer changes its verdict.
- A finding that needs a sentence to be read against its plain sense does not count: its reviewer withdraws it, or a second reader agrees, with one line why; the builder alone cannot dismiss it. That never goes for a finding about a limit of the project, or one that somebody showed by running it.
- A doubt about lost data or security stays open until somebody shows that it is unfounded.
- Where others can read it, name the place and the kind of such a fault, never how to provoke it.

## Fixing
1. Ask what else is broken for the same reason, and fix all of it at once.
2. For code, first write a test that shows the fault.
3. After one fix that did not hold, look the cause up before the next one.
4. The next review covers the fix, what it touches, and the faults that were open.

## When it does not get done
Count the reviews of one goal that found a real fault. A new pull request or another reviewer does not start the count again.

- **After the second:** one more small fix is fine if all old faults are closed and only that is left.
- **Otherwise stop patching.** Ask a fresh session for a second opinion on the approach: give it the goal, the change and the faults, not your own idea. If the user chose `hardcore` or `extreme`, ask them before you do. Then change the approach, or take out the part that fails when the rest can stand alone. One more review follows.
- **Still a real fault?** The user decides: give up that part, promise less, accept the fault, or go on.
- **Nobody is there?** Leave it as a draft with one question and go on with other work.

Why: in this template's own history, 21 of 58 faults found in later rounds came from a fix, and a third of the rounds after the second still found something new.
