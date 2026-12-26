---
when: A change is finished, or you are unsure who has to check it
checked: 2026-12-25
---
# Who checks a change

What a mistake could cost decides, not the size and not the kind of file.

| Tier | A mistake would | Who checks |
|---|---|---|
| 0 | cost nothing worth a second reader: text for people, notes, records, comments, pictures, formatting. Or it is a small code change with the two proofs in step 1 | the builder reads the result once more |
| 1 | break something that can be repaired | one fresh session that built none of it |
| 2 | lose data or do something that cannot be undone, leak a secret or private data, spend money, open access, or let an agent go beyond what its user allowed | one fresh session with the strongest model you have. It names the harm first, then tries to cause it in a scratch place |

## Usual way
1. **The builder writes one line:** the tier and the worst case. A small code change without another reader needs two proofs: a test seen failing without the change and passing with it, and one ordinary, correct case tried by hand that still works. Without both it is Tier 1. So is code whose mistake reaches somebody before anyone notices it, such as a wrong amount on an invoice. Small parts that depend on each other may share one test that runs them together. Why the ordinary case: of 24 small past changes that came with tests, eight had a real fault, and six of those turned something ordinary and correct away.
2. **Text that tells an agent what to do** counts by what following it leads to. A page on who may spend money is Tier 2, a hint about style is Tier 0. For the files that steer agents see below.
3. **The reviewer corrects the tier** when it is wrong, up or down, and says why.
4. **The project's list,** where there is one, can demand Tier 2 for certain files: `agents/sensitive-paths.txt` (optional integration: sensitive-list), or `.github/sensitive-paths.txt` (optional integration: sensitive-list). `python3 tools/review_tier.py` (optional integration: review-tier-tool) reads it. No agent goes below that, except for an exact [revert](take-back-a-merge.md).
5. **A step that cannot be undone,** such as deleting the only copy of something, is Tier 2 by itself, however small the code is. It needs both: the user's yes to that step, and a second reader who looks before it happens. A copy stays until the result has been compared.
6. Too large to keep in view? Split it. Size alone does not raise the tier.

## Which model reviews
- The review row of the project's model table, if there is one. When that model is not available, take the next strongest of a company that may already read the project, without asking, with the effort in the table, else no higher than the advisor's.
- One model for everything is enough. Use a fresh session, and tell the user once that such a review finds less.
- Why Tier 2 gets the strongest: on six changes with 28 known faults, one strong model found 21 again, weaker ones 7 to 12.

## After a push
- **The change is the same, line for line** (for example only the default branch was taken in): the verdict holds. Run this for the old and the new commit. The same number means the same change, and the reviewer, or somebody for the reviewer, posts the status again with `carried=`. No number at all means that nothing was compared:
  `git diff $(git merge-base origin/<default> <commit>) <commit> | git patch-id --verbatim`. Without `--verbatim`, Git ignores a changed indentation. If `git merge-base --all` names more than one commit, look at the difference instead. A different number can also mean that only the lines around it moved: then a short look is enough.
- **Something differs:** the same reviewer looks at the difference and what it touches, not at everything again.

## Files that steer agents
The limits part of AGENTS.md, the settings of the agent programs, the CI configuration, the check tools and hooks, the merge script and what it reads, and the two pages that say what is allowed: `merge.md` and `ask-the-user.md`. The second part of the list names them (optional integration: sensitive-list). The script decides by the path, and for AGENTS.md by whether the text under `## Limits` differs. Without that heading the whole file counts as limits.
- **Where agents merge,** a second agent looks once before the merge, however small the change, also at a revert. Tier 1 is enough, and that agent goes deeper when it finds a reason. Its question: may agents now do more, or is less checked? Then the user says yes first: [merge](merge.md).
- **No look is needed** when the user made the edit with their own hands, or when a template update left the files exactly as a fresh project from that release has them. Tell the script: `--no-look "user edited it"` or `--no-look "same as template release <tag>"`.
- This stops mistakes. It does not stop an agent that holds the user's credentials and means harm.

## Other cases
- **The project's line "Second reader" says `every code change`:** then no code is Tier 0, except an exact revert.
- **A tier that changes nothing for the user** is not worth a discussion. In doubt between two, take the higher and go on.
- **The change edits the list or the tool itself:** use the copy on the default branch, `git show origin/<default>:<path>`.
- **The user wants more or less checking:** do that. Say once what is then not checked. If nobody reviews it, post no status and merge without the script, as [merge](merge.md) step 4 says, since the script asks for one where agents merge. A GitHub rule can ask for it too.
