# Review tiers

A review tier says how much independent review a pull request needs before it can merge. It is not a model tier. Compute it from the diff against the base branch with the project's review-tier tool; if the project has a merge guard, the guard computes its own floor from the same diff, so never post a tier below it.

## Compute it

A tier that decides how a change is reviewed (the orchestrator's decision, the reviewer's) must not come from the checkout under review: a change to `tools/` (optional integration: review-tier-tool) or to the sensitive list would set its own floor. Pin the head and run the default branch's copy of the tool with its list:

```
git fetch origin <default>; tmp=$(mktemp -d); git archive origin/<default> tools agents | tar -x -C "$tmp"
python3 "$tmp/tools/review_tier.py" --base origin/<default> --head <reviewed-sha> --sensitive "$tmp/agents/sensitive-paths.txt"
```

In a repository that is not a template project, add `--plain-repository`, as [A plain repository](#a-plain-repository) says. Without a remote, write `<default>` for `origin/<default>` and skip the fetch. If the default branch has a `.github/sensitive-paths.txt` (optional integration: sensitive-list), use it instead (`git show origin/<default>:.github/sensitive-paths.txt > "$tmp/list"`). If the default branch lacks the tool or the list, follow [Tools](#tools). Who runs the tool, and when, stands in [The tool](tier-by-hand.md#the-tool) with its options, and what it counts in [What it computes](tier-by-hand.md#what-it-computes).

## Tools

For the review-tier tool and the reviewed-files tool, use the first that exists, and never one from the checkout under review:

1. The project's `tools/` (optional integration: review-tier-tool), from the default branch.
2. Else this skill's `scripts/` copy, only from a [trusted installation](standalone.md#trusted-installation), with `python3 -I -B` from the reviewed checkout.
3. Else compute the tier by hand, as [What it computes](tier-by-hand.md#what-it-computes) says, and treat doubt as Tier 2. The reviewed-files manifest has no by-hand route: step 7 in [Finish a review](finish-review.md#land-the-record-then-post-the-status) says when it is needed and what to do then.

How to take a copy out of the repository, and what to do when Python is too old, stands in [Running a copy](tier-by-hand.md#running-a-copy).

This holds for the tier the builder reports too, with one exception that can only raise it: where a builder charter names the checkout's own tool, the builder also runs that one and reports the higher of the two tiers with its evidence.

The sensitive list is the project's from the default branch: `.github/sensitive-paths.txt` (optional integration: sensitive-list), else `agents/sensitive-paths.txt` (optional integration: sensitive-list). With neither, pass this skill's [default list](../assets/sensitive-paths.txt) from a trusted installation with `--sensitive`. That list holds common paths only: a change to any other file of a kind named under [What it computes](tier-by-hand.md#what-it-computes) (CI of another forge, another dependency manifest, another agent's instruction file) is Tier 2 as well.

## A plain repository

A **template project** has on its default branch, at the top or in any folder, a review-tier tool, a sensitive list of its own, a merge guard or `.copier-answers.yml` (optional integration: copier). A repository whose root rules name another merge guard counts as one too, and so does one with such a project in a submodule or with these files under other names, although the tool cannot see that. If you cannot tell, treat the repository as one. In a template project the tool's result stands as it is.

In any other repository, run the tool with `--plain-repository` and with the default branch as `--base`. It refuses the option when that branch shows a template project; then run it without. When no changed path is sensitive, old and new paths both, the option counts four cases differently from the table below:

- A rename without changed lines counts as an ordinary change with no lines, judged by both paths.
- A deleted Markdown file counts as ordinary changed lines.
- An added or changed image (`.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`) is Tier 1.
- Size alone does not make a Markdown-only change Tier 2. Above 50 changed lines it is Tier 1.

A deleted file that is not Markdown, any other binary file, a renamed image included, and any sensitive path stay Tier 2. By hand, compute the same. Report both tiers, with and without the option, and the case that made the difference. Then make the content check under the table: it still raises the tier.

## Tiers

| Tier | When | Review | Who posts `agent-review` |
|---|---|---|---|
| 0 | At most 50 changed lines, every changed file Markdown, no sensitive path, no deleted or renamed file, no binary file | Builder self-check and CI | The builder |
| 1 | At most 300 changed lines, no sensitive path, no deleted or renamed file, no binary file, and either a non-Markdown file or more than 50 changed lines | Independent reviewer (different role from builder) in a fresh session (a new session with no memory of the build), with a model at least as strong as the builder's and at least at the `medium` floor by default | The reviewer |
| 2 | More than 300 changed lines, any sensitive path, any deleted or renamed file, or any binary file | Fresh session (a new session with no memory of the build) in the reviewer role, with the security lens and mechanical evidence. Apply [reviewer strength](reviewer-strength.md) | The reviewer |

At Tier 2 the security lens always applies, whatever the item's Security review line says, before the verdict. The reviewer's charter and brief say where its record goes. The pass itself is never optional.

Authority-bearing rule text sets who may act, merge, approve or use credentials, and under what conditions. Raise to Tier 2 at any size for a change to authority-bearing rule text (does it change who may do one of those things or on what terms?), a grader or evaluator (can it change how a result is scored or accepted?), or security code (can it change how a security control enforces its boundary?). Use sensitive-path patterns where paths identify these files. Otherwise raise from the diff. The reviewer or orchestrator also raises the tier for other risks. In doubt, raise it and name the concrete risk as the reason. Never lower the computed tier. A file that tells agents what to do is never Tier 0, whether the sensitive list names it or not. Apply this content check before reviewing, before a builder finishes at Tier 0, and at the two landing tier checks in [Finish a review](finish-review.md#land-the-record-then-post-the-status).

## Reviewer strength

This section is now in [Reviewer strength](reviewer-strength.md).

## Land the record, then post the status

This section and "The status" are now in [Finish a review](finish-review.md), read from the same source as step 3 of [the skill](../SKILL.md) says; hold if it is missing. Read what to record, and the target check, there before you read the diff, at any tier. When that check stops a review or a merge, what the dispatcher and the builder do next is there too.

For the orchestrator, about the `agent-review` status: You never post it for a reviewer.
