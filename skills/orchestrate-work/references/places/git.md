# Place: Git without a forge

For a local repository, with or without a remote that is not GitHub. There is no pull request and no place for a status.

- **Unit:** one branch per topic from the default branch, in its own worktree. Where a rule says pull request, read branch.
- **Version:** the full commit SHA. A new commit ends the review. This is the head.
- **Compare:** `git diff <default>...<sha>`, and `git diff --name-status <default>...<sha>` for deleted and renamed files.
- **Checks:** the project's own tests, run on that SHA in a clean worktree.
- **Tier:** from the diff, as step 5 opens it.
- **Units that depend on each other.** As a rule nothing merges here during your run. A unit that is right only on top of another always waits: deliver the first and report the second as blocked, with what unblocks it: the first one in the default branch. If each is right on the default branch alone, but they touch the same files, shared ones and decision records too, or change what the other reads, build them side by side from the default branch, put them together as step 2 says, and report the order. Where the project's own `agents/protocols/parallel-work.md` (optional integration: parallel-work-protocol) asks for a sequence, follow it.
- **Work item and forge are two questions.** With a work item, the landing procedure runs here too: record commits, the item's move and their checks. Nobody posts anything here, item or not. For a push, the rule below holds, item or not.
- **`Docs to update:` line** with a work item, or where the project has `merge-work`: in the builder's final report, or a light item's own section. Copy it unchanged into the reviewer's brief; the reviewer writes it into the record.
- **Record:** the work item's own record where the project tracks items. Otherwise `reviews/<branch>.md` in the main folder of the repository, never in a worktree that gets deleted, with `-` for anything but letters, digits, `_` and `.` in the branch name. Before the reviewer starts, you keep this one file out of every commit: `mkdir -p "$(git rev-parse --git-path info)" && printf '\n%s\n' '/reviews/<branch>.md' >> "$(git rev-parse --git-path info/exclude)"`. Never exclude the folder: that would hide the project's own files too. If the project has a file of that name already, use a free name in both places. The reviewer writes its entry there. It takes the place of the pull request text.
- **Test reports:** no file of their own. The reviewer's entry holds what is needed.
- **Hand back:** the branch and the full SHA, with the rest of step 10. Say in which order several branches should be merged.
- **Undo:** before a merge there is nothing to undo: leave the branch unmerged. After a merge, in its own worktree, `git revert -m 1 <merge-sha>`, or `git revert <sha>` for each commit of a fast-forward.

Without a remote, read `<default>` where a command says `origin/<default>`, and skip `git fetch`. Nobody pushes, unless the confirmed brief asks for a push. Then the briefs you write say who pushes which branch, never the default branch. The reviewer pushes only the record commits of the landing procedure, and only when its brief says that a push is asked for.

## Gates this place lacks

| Gate | What happens |
|---|---|
| The `agent-review` status | Nobody posts one. The verdict stands in the record, and it opens no merge |
| CI | The project's own tests on the exact SHA stand in for it. The evidence is the command and its result. Say that there is no CI. This is for the review only: a merge still needs what `merge.md` asks for |
| The merge guard, under a merge policy | It cannot run without GitHub. Under policy `agent` there is then no gate: merge nothing and hand back. Under `owner`, `merge-work` in a session that holds the owner's grant stays the only route. It begins with a fetch from `origin`, so without a remote it cannot run. Where it cannot run, and in every other case, merge nothing and hand back. Never merge by hand instead |
| The reviewed-files manifest | Not made: no guard can read it here. The exact SHA is the record of what was reviewed |
| A push of the reviewer's record | The record commits stay on the branch, and are pushed only when the confirmed brief asks for a push. Instead of a pull request's live head, the reviewer checks that nobody else moved the branch, before its first record commit and at the end |
| A reviewer or builder charter | The limits in the brief template hold on their own |
| The review-tier tool or the sensitive list | This skill's copy from a trusted installation, else by hand with doubt as Tier 2 |
| Rules that mention this workflow (there are no root rules, or they were read and name no merge policy) | Work under the repository's own rules, still with a separate builder and reviewer above Tier 0. Commit no workflow files. Hand back, or merge as [Without a merge policy](../merge.md#without-a-merge-policy) says |

**Another forge** (GitLab, for example): use this file, merge nothing and end in a hand-back. If a pull or merge request is open there, name it in the hand-back.
