---
when: The talk gets long, or somebody will build from it
checked: 2026-12-25
---
# The plan

A private file that keeps the user's answers when the session is shortened, restarted or handed over. A short piece of advice needs none.

- **Where:** the place the user names, else `work/plans/<date-topic>/plan.md` when Git ignores it, else `~/.agents/plans/` (optional integration: private-plans). Never in a place that Git would commit. Tell the user the path once.
- **What:** the goal and how they will see it, each answer in their own words with its question, the decisions with the reason, your own choices, open questions, and the next step. Template: `assets/plan.md` in this skill's folder. Leave out what does not apply.
- **Never:** passwords, keys or private data, also not inside the user's own words. Write `[left out: <kind>]`.
- **When:** after each round. Read it again when the session was shortened or resumed, and check its state against the project before you go on.

`python3 -B advisor-plan-tool.py save | record | check` from the skill's `scripts` folder (`--help` shows how) writes it safely and lists what is missing. The list is a reminder, not a gate. It refuses only a place that Git would commit and an update that would lose or change an answer written with `record`; answers typed in by hand are yours to keep. `save` prints the path it used. Is that not the one you gave? Then the plan there has changed since you read it: read it, and keep one of the two.

Somebody who takes over gets the path and the next step, or a short version without private content if they cannot open the file. The user's exact words never go into a commit or a pull request: write one dated line in your own words.
