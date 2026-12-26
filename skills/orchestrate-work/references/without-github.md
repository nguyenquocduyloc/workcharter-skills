---
when: There is no GitHub, only Git, another forge, or a plain folder
checked: 2026-12-25
---
# Without GitHub

The steps stay the same. Only these things change.

| | Git, or another forge | A folder without Git |
|---|---|---|
| One part | one branch | one file or folder |
| Exact version | the full commit id | a numbered copy |
| What changed | `git diff <default>...<commit>` | `diff -r --no-dereference <copy from before> <result>` |
| Checks | the project's own tests on that commit, in a clean worktree | see below |
| Verdict | in the hand-over; for the next session also in `reviews/<branch>.md`, kept out of commits | `<result>.review.md` beside the result, not inside |
| Handing over | branch and commit; with several branches, the order | the path and the number of the copy |
| Taking it back | leave the branch unmerged, or `git revert` | put the copy from before back, or remove a result that is new; replace it, do not copy over it |

There is no CI and no `agent-review` status: say so, and give the commands with their results. The shipped merge script cannot run here either. Where the project's line says that agents merge, do it after the review that the tier asks for, as [merge](components/merge.md) says under "Without GitHub". Anywhere else hand over, and merge only after the user's yes to this work.

Push your own branch where the project's limits allow it. Never push the default branch without the user's yes. A review record goes into the main folder, not a temporary worktree. Keep it out of Git with one line, a slash and then its path, in the file that `git rev-parse --git-path info/exclude` names, not in the project's own ignore file. A slash in the branch name becomes a hyphen in the file name. Overwrite no record that exists. If a part needs work that is not merged yet, say so in the report and let the lead decide.

## A folder without Git
1. **Before you start,** copy what is there to `<result>.review/before`. Copies from earlier work keep their names, take the next free one. Builders that work at once each get their own copy. Write only the files that the task names. Do not change the sources, and show at the end that they are the same.
2. **Before each review,** copy the result to `<result>.review/v1`, then `v2` and so on. The reviewer reads that copy. Never edit one: change the result and make the next number. If the work changes the rules or checks that judge it, those in `before` count.
3. **Before you hand over,** run `diff -r --no-dereference <result>.review/v<n> <result>; echo $?`. Only a `0` with nothing above it means that this is the version that was checked. `1` is a difference, `2` a file it could not read, and an error line counts even beside a `0`. Without the option it follows links and calls a link and a copy the same. It does not see changed permissions: name those yourself.
4. **Checking a document:** calculate every figure again, trace every claim to its source, name sources that contradict each other, and look at the finished form. Figures that somebody will pay or decide on, and legal or health matters, are Tier 2.
5. **Before you put the old copy back or remove a result,** run the same comparison. If somebody edited it since, ask first, or their work is lost.
6. Hand over only the result, not the copies or the record. Sending it, or putting it in place of something in use, is the user's step.
