# Skill checklist

## Front matter
| Field | Rule |
|---|---|
| `name` | Required. Up to 64 lowercase letters, digits and single hyphens, the same as the folder |
| `description` | Required. Up to 1,024 characters: what it does and when to use it. The main use comes first, because long lists get cut |
| `metadata.invocation` | Optional, `user`: only the user starts it |
| `metadata.requires` | Optional, `work-tracker`: it is useless outside a project made from this template. Rare |
| `license`, `compatibility`, `allowed-tools` | Optional: the licence of an imported skill; what the environment needs; tools, separated by spaces |

`metadata` is one level deep, and its values are text. A field that only one agent program knows goes into that program's copy.

## Body
- It opens with the goal. The steps are in order, and somebody can see whether each one worked.
- About 1,000 tokens in `SKILL.md`, 2,000 in each reference. More is a sign to split, not a fault.
- A file that is read on every use is named in one line at the top. Any other is named in the step or table row that needs it.
- One fact stands in one place. No `TODO`, no secret, no personal path.

## Paths
- Inside the folder: a relative link, such as `[rules](references/rules.md)`. Never a link that leaves the folder.
- Outside the folder: in code marks, followed at once by `(optional integration: <name>)`, with a way to go on without it. Example: read `work/ACTIVE.md` (optional integration: work-tracker), or use the list the user gives you.

## Imported
A file **PROVENANCE.md** beside it: address, commit, author, licence, what you changed, date. The licence must allow passing it on.
