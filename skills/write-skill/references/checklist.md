# Skill checklist

A skill follows the open Agent Skills format. Only the fields below are allowed in `SKILL.md`; a tool-specific field is generated into that tool's copy, never written here.

## Front matter

| Field | Rule |
|---|---|
| `name` | Required. 1 to 64 characters: lowercase letters, digits, single hyphens, no leading or trailing hyphen. Equals the folder name and is unique across all skills. |
| `description` | Required. 1 to 1024 characters: what it does and when to use it. |
| `compatibility` | Optional. 1 to 500 characters: environment requirements only. |
| `metadata.invocation` | Optional, `user` or absent. `user` means only the user starts it (shared state, spend, approval). Absent means any agent may. |
| `requires` under `metadata:` | Optional, `work-tracker`. Set it when the steps create, read or move work items, or need the project's own tools or work records. It also turns off the portability checks for that skill. A bulk install skips tracker-bound skills unless asked to include them; installing a skill by name copies it either way. |
| `license` | Optional. Only for an imported skill: the upstream license. |
| `allowed-tools` | Optional, experimental. Space-separated; no commas. |

`metadata` is a map of strings, one level deep.

## Body

- [ ] Opens with what the skill does and when it applies.
- [ ] Steps are ordered and concrete; verification is a command, a check or an observable result.
- [ ] Stop conditions are explicit.
- [ ] Aim for 1,000 estimated tokens in the body and 2,000 in each reference. The project's skill checker may report notes above those budgets. Put detail in `references/`.
- [ ] File references follow the [file path rules](#file-paths).
- [ ] Each routine local read has one `Normal-path read:` line in `SKILL.md` followed by its backticked path from the skill root. Include routine reads reached through references. A file that only a later step opens gets no such line: that step names it.
- [ ] No `TODO` placeholders.
- [ ] No secret, personal path or machine-specific assumption.
- [ ] No tool's invocation syntax. A portable skill names no repository commands or repository paths; it refers to the host project's tools in general terms, with a manual fallback. A command that belongs to an annotated optional integration, or to a script the skill ships, may be named. A tracker-bound skill names the commands it needs.
- [ ] Routing (who owns an item, which status it moves to) is in the role charter, not here; a fact lives in one place.

## File paths

Write each file reference as an inline Markdown link or in backticks. Use one literal path per code span. A relative Markdown link resolves from the file containing it. A destination starting with a single slash resolves from the repository root, so a portable skill never uses one: like a backticked absolute path, it counts as outside wherever it points. For a backticked path, the checker tries the source file's directory, then the skill root, then the repository root (the first path component must exist there), then the source file's directory again as a fallback; a path beginning with `./` or `../` resolves from the source file's directory only.

These rules apply to portable skills, meaning skills without `requires: work-tracker`; that declaration turns off every check in this section. Keep a portable skill's required files inside its folder. The checker reports an error for a local Markdown link that points outside that folder or starts with a single slash. It warns about a backticked path outside the folder that lacks the [optional-integration annotation](#optional-integrations), a `Normal-path read:` declaration outside the folder, and a recognizable bare path in prose. The bare-path warning also covers paths inside the skill folder, and an annotated bare path still warns. Errors always fail the check. Warnings fail only a strict check.

## Optional integrations

After the closing backtick of an optional outside path, add one space and `(optional integration: NAME)`. Replace `NAME` with a lowercase kebab-case name. The annotation goes on the same line as the code span and covers only backticked paths and only that span; a bare path with the annotation still warns. Provide a fallback that works with the skill folder alone. For example, read `work/ACTIVE.md` (optional integration: work-tracker) when available and use the item list supplied by the user otherwise.

## Imported skills

- [ ] A `PROVENANCE.md` beside it holds the source URL, commit, author, license, what changed and the date.
- [ ] The upstream license allows redistribution with this template.
