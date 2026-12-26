---
name: record-decision
description: Records a significant technical or process decision as a numbered decision record with options, outcome and consequences. Use when choosing between real alternatives, reversing a past decision, or when asked why something is the way it is and no record exists.
---
# Record a decision

**Goal:** somebody who comes in six months understands why, without asking anyone.

**Worth a record?** Only when the choice is hard to reverse, costly, touches security or several parts, or will be questioned. Otherwise put it into the pull request or the work notes. A small correction of a record goes into the record itself.

1. **Read the records there are.** What the user decided or forbade stands until they change it. What an agent decided is a suggestion: choose differently with a new record that replaces it and says why. Never work around one in silence.
2. **Create the file** with the project's tool, `python3 tools/new_adr.py "<title>"`, and `--supersedes <number>` when it replaces one (optional integration: decision-record-tooling). Without the tool: the folder that holds the records, or a new folder **decisions**; the next number after the largest, replaced and archived ones included. Look again just before you save that the number is free.
3. **Name who decided.** Name the user only when the user chose it, and say where: a dated line in your own words. Otherwise the decider is `agent`.
4. **Write it,** short and active, "We will use X because Y": the question and what matters, at least two real options with their trade-offs, the outcome with its reason, what gets better and worse, and how somebody will see whether it was right.
5. **Set the status.**
   - `accepted`: the user chose it, or it is a choice an agent may make.
   - `proposed`: it touches a limit in the project's `AGENTS.md` (optional integration: project-rules), such as deleting, publishing, money, access or a security hole, or it changes something the user decided. Ask the user, or put the question into your report when another agent started you. Nobody there? Leave it `proposed`, build only what can be undone, touches none of these limits and does not go against what the user decided, and go on with the rest.
6. **Check:** the project's check (`python3 tools/check.py`, optional integration: project-check), or read the file back: links, number, date, status, a summary of one sentence.

Two records of the user contradict each other? Ask which one holds. No secrets, private data or personal paths in a record.
