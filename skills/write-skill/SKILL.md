---
name: write-skill
description: Creates or revises an agent skill. Use when a procedure should become a skill, when fixing an existing skill, or when asked how to write one.
---
# Write a skill

**Goal:** an agent that sees only the description opens the skill at the right moment, and finishes the job with the skill's folder alone.

A skill is a procedure for a case that comes back. A fact that every session needs goes into the project's rules, a one-off into the pull request or the chat. Does a skill for this job exist? Improve that one.

1. **Read** the [checklist](references/checklist.md).
2. **Create** `<name>/SKILL.md` where the project or the agent tool keeps its skills. No such place, or writing there is refused? Make the folder `<name>` in the working folder, and tell the user where it is and where it belongs.
3. **Description first.** What the skill does and when to use it: this is all an agent sees before it opens the skill.
4. **Before you shorten, split or move rules,** let somebody who does not write the new text list the rules it must keep, those on data, secrets, money and permission first. Alone, make that list yourself before you write. Compare it with the result, and name what is lost on purpose.
5. **Write the body:** the goal, the usual way in order, how to see that it worked, when to ask. Say what is binding; the rest is a suggestion.
6. **Move detail** that only some cases need to `references/`, commands to `scripts/`, templates to `assets/`.
7. **It has to work alone.** Whatever lies outside its folder is optional: mark it, and say what to do without it. Name no tool that only one agent program has, no secret, no personal path.
8. **A skill that spends money or changes what others see** gets `metadata.invocation: user` and the user's yes, unless its own steps ask first, as `merge-work` (optional integration: merge-work) does.
9. **Try it:** copy the folder alone into an empty one, and let a fresh agent do one real task with it. No second agent? Go through the steps there yourself. Then the project's skill check, if it has one, else the checklist by hand.

## Ask first
- The skill needs a secret, or access that nobody has described.
- It comes from somewhere else: look at its licence, and keep source, commit and licence beside it.
