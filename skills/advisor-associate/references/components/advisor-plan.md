# Advisor plan storage

Every mode creates a plan at the user's first answer and updates it before the next round. Reread it after compaction or on resuming. A plan starts `draft`, becomes `confirmed` after the required confirmations, and becomes `done` when the advice, critique, brief or work is delivered. A draft confers no grant. The advisor plan is separate from any tracked delivery plan. Without a forge, a saved revision or versioned deliverable is the review head: apply the confirmed quality evidence and fallback to it.

Keep only decision-bearing user words verbatim. Omit secrets and private personal data as `[omitted: <kind>]`. Keep approvals and named-risk acceptances verbatim only in the private plan or original conversation. On resume, reconcile the plan with available records and restate progress before the next question. On request, refresh the plan's `Resume` section and hand off a path and a short kickoff naming the skills, next step and any pending questions. Give recipients who cannot read the plan a sanitized summary. Never carry words verbatim into tracked artifacts.

## Show your own choices

Before you decide an open point yourself, look at what it does, not at how technical it sounds. It is a **user-only choice** when it settles one of these:

- `access`: who or which device can read, change, delete or decrypt the user's data,
- `credentials`: where a password, key or login is kept and who can use it,
- `personal`: which personal information reaches another person, a company, a message or a shared place,
- `money`: what costs money the user has not allowed,
- `loss`: which of the user's own files, versions or records are deleted or overwritten for good, or when.

The safer option counts too: "computers cannot delete old backups" settles `access`. These do not count, each for its own name only: for `personal`, files on the user's own computer that only they can read; for `loss`, a start time, the work's own log, or a file it can make again from files that still exist. A backup copy counts.

Ask once about each such choice, on its own. Put its limits, its exceptions and every case still open into the question, with the number you propose: how many changed files stop the erasing, which computers would hold a password. A question about where something is stored or sent names the private data in it and asks outright, without a recommendation, whether it may leave the user's devices or reach an outside service. Only an answer of the user that names it or, when asked about it, hands it to you, or a checked fact that leaves no choice, settles it. A pick of something else settles only what a checked source shows it leaves no choice about. Never put a user-only choice in the `📌` list: neither silence nor words you showed settle it. When the user hands you one, record your pick under `Decisions` with the answer id and tell them its exact value. Permission to act stays a separate question.

Tell a spawned agent or the reader of a brief to bring every open user-only choice back to the user, or to you if you started them, and to list their own choices. Leave them other open details by name, never “whatever is left open”.

Record each other choice you made yourself in the plan's `Advisor-decided` section, with its effect in plain words, and show it to the user for veto:

| It comes up | The user sees it |
|---|---|
| Before the user accepts | In the `📌` list at Confirm or, in Explain, beside the restated objective |
| Later, in Advise or Explain | With the answer that uses it |
| Later, in Brief | In a box before you deliver the brief |
| Later, in Implement | In the final report |

A plan entry is no proof that the user saw it. End each line with `— touches: nothing — shown: not yet`, and once the choice itself stood there name the place: `box 3 item 2`, `question Q7`, `message 4` or `final report`. Before you write `nothing`, hold the line against the five names above. If one fits, ask the user, or cite the answer that settled it under `Decisions`. The checker refuses anything else, and a `done` plan with a line not shown.

Only the words the user read count. A heading, a range of ids or a private log shows no choice. A shortened line shows only what it still says, so put every part of the plan line into the box.

## Before you deliver

Do this in every mode before you deliver anything, and again after each change to it. Look at [what the answers do together](advisor-asking.md#what-the-answers-do-together), go through it and the plan line by line, then use [the fresh reader](advisor-rounds.md#the-fresh-reader). In Implement also look through the finished work, a builder's part included, for user-only choices it made or changed, and for choices that change what the user gets or when it stops. Each choice, number, limit, check and step needs one of these:

- an answer of the user that names it or, as a checked source shows, leaves no other choice,
- a choice the user handed to you, recorded under `Decisions` with its answer id and told to them with its exact value,
- a checked fact, such as a rule of the project, or
- if it is not a user-only choice, words in a box or message the user has read that say it, named on its `Advisor-decided` line. Outside Brief the message you are about to send counts too, when the choice itself stands in it.

Use as many boxes as it takes.

## Files and edits

Try the user's explicit directory, then `work/plans/` (optional integration: work-tracker) if the tracker root and each directory down to the plan are ignored and untracked, then a private workspace folder under ~/.agents/plans/ outside Git. Use a new directory per plan, <date-slug>/plan.md, and keep attachments and scratch files inside it. Recheck privacy in every enclosing checkout before each write, attachments and scratch included. If no location is private and writable, keep the plan in-session. The tool prints why it rejects an explicit path, then the path it used or “in-session only”.

Use the template from the skill entry, with the current skill, mode and intensity, and the tool, `python3 -B advisor-plan-tool.py <command>`, from the skill’s scripts folder. All plan and user text goes through stdin. Use only redacted decision-bearing bytes, and keep them in-session if your tools cannot separate stdin from arguments.

- Create with `save DATE-SLUG [PLAN-DIRECTORY]`. An explicit location needs its own empty directory.
- Record an answer with `record PLAN Q-ID` and its bytes; that moves the question into `Answers`. Give each recorded excerpt a Q-number, including outcome answers and named-risk acceptances. Write the question as asked, with its options and topic id: an answer settles no more than that, and a line under `Decisions` that cites it says no more. Anything wider is open. What the user adds is its own answer. Preserve blocks byte for byte, with CR, CRLF and outer whitespace. Use attachments for other multi-line fenced content. Then refresh `Resume`.
- For other edits, reread the verified private file, keep every answer block as it is and send the updated file to `save DATE-SLUG PLAN DIGEST`, with the exact path and SHA-256 of the bytes you read. After a rejected update confirm which plan to use before continuing elsewhere.
- After each edit run `check PLAN`. Fix errors first. Continue a loose plan in its format, with its exact path and digest.
