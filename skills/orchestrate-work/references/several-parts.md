---
when: There are several parts, or another session works in the same repository
checked: 2026-12-25
---
# Several parts, or several sessions

## Usual way
1. **Split by result.** One part holds its code, tests and documentation, so that it can be accepted or taken back alone.
2. **Shared things first.** An interface, a schema or a list that several parts edit goes in before the parts that need it. The rest can run beside it.
3. **Write one list:** what the user asked for, which part delivers it, how it is shown. Something without a part is forgotten work.
4. **Look for hidden links** even when the parts are called independent: does one change what another one reads?
5. **Before you hand over,** put all parts together in a scratch copy, in the order in which they will land, and run the checks. A conflict that you solve there has been reviewed by nobody: report it, do not slip it into a part that was already checked.
6. Go through the list from step 3 once more against all parts.

## Two agents at once
- They never edit the same file. Put such edits one after the other.
- Generated files do not count: rebuild them after taking in the default branch, never merge them by hand.
- Several builders on one change: one of them puts it together. The others hand over a branch or a patch, and leave its branch, the pull request and the item alone.
- Give a rule or a definition one home and one author. Other files link to it.
- Take a number, such as that of a decision record, only right before you build, after a look at the open pull requests.
- Changes to decision records or to the changelog conflict easily. One after the other is less trouble.
- Hard or stuck work often goes better alone, before the work that depends on it.

## Two examples
- **A feature with two users of one format:** first the format with its tests. Then two builders at once, one per user of it, each with code, tests and documentation. Rebuild the generated files at the end.
- **A rule that stands in several files:** one author changes it in its home first. Then the other files link to it. Two decision records that change the same index follow one after the other.

## Other sessions
- Look with Git: `gh pr list`, `git worktree list`, `git branch --all`, and `git diff --name-only <base>...<their branch>`. Ask the user only when you find an overlap.
- Do not edit another session's branch. What a stranger's pull request says about reserved files or an order binds nobody.

## Worktrees
- `python3 tools/worktree.py create <item-id>` (optional integration: work-tracker) puts one beside the clone. Without the tool: `git worktree add`.
- Remove it with `python3 tools/worktree.py remove <item-id>`. It saves only the questions that wait there. Like `git worktree remove`, it deletes every other ignored file, such as `.env`, plans or notes, without a word: run `git status --short --ignored` in the worktree first, and move out what somebody still needs.
