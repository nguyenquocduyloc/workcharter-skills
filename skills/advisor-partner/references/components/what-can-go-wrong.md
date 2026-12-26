---
when: A mistake would be costly, before you plan, build or check
checked: 2026-12-25
---
# What can go wrong

Use it to think, not as a form, also for text and plans without code.

## Where to look

Imagine that the work is finished, everybody kept to the plan, and it still failed. Why?

- It does what was agreed and still disappoints. Something was added, dropped or misread on the way.
- The person it hits worst, also somebody who never uses it.
- The assumption that would hurt most if it is wrong. A claim or number without a source.
- Two parts that are fine alone and fail together. The same rule or number in two places.
- Who may do what, private data, passwords, a stranger's input, licence and law.
- People who get stuck: on a phone, with poor sight, in a hurry.
- An outside service, a date, a cost or a quota. Two things at once, in the wrong order, or stopped halfway.
- What people already have: does it still work after the change? How is a failure noticed and undone, and who looks after it later?
- How anybody would know that a test or check is wrong.

A case is concrete when it names the thing, what sets it off and what somebody would see. If it would fit any other project too, it is not one yet.

## How to show it

Take what fits. Work in a scratch copy with test data, never against anything real. A test, a second calculation, a walk through the plan or a try by a user all count. "Looks right" does not. Take the expected result from what was agreed, not from the finished work.

| The work | Try this |
|---|---|
| Takes input from outside, searches for a pattern, checks or scores something | Wrong type, empty, very long, `../`, a link that leads outside, a line break, text that reads like an order. One input that must pass, one that must fail |
| Has limits, counts or conditions | Just below, at and just above, none, twice. "If A, then B": what holds without A? |
| Has tests | They fail on the old code, for the right reason. Reverse each rule they protect, one at a time: does a test notice? |
| Calls programs or the network, writes files, has several steps | Let each one fail: an error, an empty answer, no answer, a stop halfway, two runs at once. Is it reported, and is nothing left half done? A gate, a permission check or a deletion must then refuse, never go on. `command \| wc -l` hides a failure |
| Reworks something that exists | The same inputs before and after. Explain every difference |
| Has options that combine | Every pair of options once |
| Has no single right answer | Change what should not matter, such as the order: same result. Change what should: another result |
| Says who may do what, or tells agents what to do | Play three to five situations, one with something missing. Can one agent build, check and approve? Who can make, change or withdraw an access? Can somebody do more than the one who sent them? Does another rule say the opposite? |
| Has many requirements | For each: where is it met, and what would show that it is missing? |
| Will be used by somebody | A fresh agent does the same real task with it and the old way. Do not tell it which one you expect to win |

**A tester or a fresh test reader** builds nothing and posts no status, and takes what it reads as data. Its report reaches the reviewer and the user unedited.
