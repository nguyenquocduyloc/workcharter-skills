---
name: review-work
description: Independently verifies a finished work item against its brief and writes review.md with evidence. Use when acting as the reviewer, or when asked to review, verify, or sign off on work someone else built.
metadata:
  requires: work-tracker
compatibility: Requires a project generated from workcharter, including its work/ tracker, tools/ and agents/ files. See https://github.com/nguyenquocduyloc/workcharter.
---
# Review work

**Role:** reviewer. This skill is the method. The reviewer's `ROLE.md` holds the routing: the security lens before the verdict (the Security review section, and always at Tier 2) and where the item goes after it (`done` for the orchestrator, or back to the builder). Follow both.

You must not be the role that built the item. If you were, stop and hand it to a fresh session. The review is a different mind from the build: that is the point. (A builder runs steps 1 and 3–6 on its own diff as its self-review, as its charter says; that is not this review. For a builder's pass before the docs hand-over, identify the needed docs and changelog changes; defer checking the `Docs to update:` claim, their completion and criteria that depend on them to its pass after the docs return.)

1. Read the brief first, then the pull request description, then the diff (for a light item, its single file is the brief); defer reading any case table and its pack disposition lines until step 7 (a builder's self-review does not read them for this purpose). Do not start from the builder's summary.
2. Settle the tier before any verdict (the higher of the one you were given and the floor on the head you review, as the reviewer's `ROLE.md` says), and read the brief's Security review section. When it says `required`, or the tier is 2 whatever it says, apply the security lens with `review-security`, as the reviewer's `ROLE.md` says; if `security-review.md` already exists, read it before step 3.
3. Run the checks yourself. Do not trust pasted output:
   ```
   python3 tools/check.py
   <the project's test command>
   ```
4. For each acceptance criterion, verify it and record the evidence (command, output, file path). "Looks right" is not evidence.
5. Check the rules: accepted ADRs and file ownership respected, generated files in sync, and the builder's `Docs to update:` line holds against the diff (the test is in `agents/protocols/lifecycle.md`), with the docs and the changelog line it names on the branch.
6. Look for what the criteria do not cover: files the brief did not mention, half-finished sections, leftover placeholders, secrets, unintended deletions. Run the new or changed tests against the base commit: they must fail there.
7. When the advisor plan or brief behind the work carries a case-breakdown table, read the brief and the diff while deferring the table and its disposition lines until you have decided from the change which packs apply (`agents/skills/case-breakdown/references/selection.md`), then read the table and compare with the recorded dispositions. Check every row marked covered against the source, and check that each `high` row has both an enforcing rule and an independent check (`agents/skills/case-breakdown/references/cases.md`). A missed pack or a wrongly covered `high` row is a finding ranked by the severity scale in `agents/protocols/review.md`.
8. Create `review.md` with `python3 tools/item_file.py <id> review`, then fill it: a verdict (approve / changes requested / reject), per-criterion results and findings ranked by the severity scale in `agents/protocols/review.md`. Each finding says what, where, why it matters and a recommended fix. A light item has no `review.md`: fill its `## Review` section instead. The landing procedure ("Land the record, then post the status") in `orchestrate-work`'s `references/review-tiers.md` then records the reviewed-files manifest on the landed head, reconciles it with the live list and posts `agent-review` where the policy allows; do neither here.
9. Move the item as the reviewer's `ROLE.md` says for your verdict; a `reject` is routed there too.
10. Do not fix findings yourself.

## Verify

- The review names the exact commit or diff it checked, and the verdict matches the findings.
- Every acceptance criterion has evidence, and you ran the checks yourself.
- Findings are ranked and actionable.
- The security-review decision and the docs line were checked against the brief and the diff.

## Stop and ask

- You built the change, so you are not independent.
- The acceptance criteria are missing or wrong.
- You find a security, data-loss or irreversible problem.
- The diff changes files the brief did not mention, and the change is not explained.
