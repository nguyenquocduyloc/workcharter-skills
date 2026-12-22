---
name: write-skill
description: Creates or revises an agent skill. Use when a procedure should become a skill, when fixing an existing skill, or when asked how to write one.
---
# Write a skill

Normal-path read: `references/checklist.md`

Use this when a procedure should become a skill. A skill is a procedure: not a fact every session needs, not a role rule, not a one-off.

1. Confirm the content is a skill. Facts every session needs go in the root agent rules. Who owns an item, its status moves and a role's limits go in the role's charter. A one-off change belongs in the pull request. If an existing skill already covers the job, improve it instead of adding a near-duplicate.
2. Read `references/checklist.md` for the front matter and the quality rules.
3. Create `<name>/SKILL.md` in the host project's configured skills directory. The name is lowercase letters, digits and single hyphens, and equals the folder name.
4. Write the description first. It says what the skill does and when to use it; it is the only text an agent sees before it loads the body.
5. Write ordered steps, explain how to verify the result, and say when to stop and ask. Say who uses it only if the steps differ by role; the role charters list the skills they use.
6. Move long detail, templates and commands to `references/`, `scripts/` or `assets/`. Follow the [file path rules](references/checklist.md#file-paths) and declare the files read on the usual invocation.
7. Write for any agent. If the steps need the work tracker, add `requires: work-tracker` under `metadata:` and write the tracker steps concretely. Keep portable steps tool-neutral. Keep secrets and personal paths out of every skill.
8. A skill that changes shared state or spends money gets `metadata.invocation: user`, and the user approves it, unless an agent role must start it and its own steps hold the gate (`merge-work`).
9. Run the host project's strict skill validation, if it has one, and resolve its findings. Without one, check every item in the [checklist](references/checklist.md) by hand.

## Verify

- The host project's strict skill validation passes, if it has one, and every item in `references/checklist.md` holds.
- Starting from the description alone, an agent can tell when to use the skill.
- The body and references meet the token budgets in the checklist, and each relative link resolves from the file containing it.

## Stop and ask

- The request is a fact, a role rule or a one-off.
- The skill would need a secret, a personal path or network access nobody has documented.
- The skill is imported from elsewhere: keep its provenance (source, commit, license) beside it.
