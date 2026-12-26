---
when: You reviewed something and have to record or post the verdict
checked: 2026-12-25
---
# Record the verdict

## Usual way
1. **Same version?** The branch must still stand on the commit you reviewed: `gh pr view <n> --json headRefOid`. If not, look at the difference first.
2. **Write the report** where the next reader finds it, unchanged: a comment on the pull request, or for a tracked item its review section. Without GitHub, or in a project that is not your user's, it goes into your report. A security or data-loss fault gets only its place and kind there, the details go to whoever started you.
3. **Post the status,** when the project lets agents merge on GitHub. It tells the merge script that a review took place, so it says only what is true:

```
gh api repos/<owner>/<repo>/statuses/<full commit id> -f context=agent-review \
  -f state=success -f description='tier=<n> reviewer=<maker>/<model> verdict=pass'
```

| Result | `state` | End of the description |
|---|---|---|
| Passed | `success` | `verdict=pass`. For a small code change that only its builder checked, also `test=<name> tried=<the ordinary case>` |
| A real fault is open | `failure` | `verdict=blocking` |
| The user accepted a known fault | `success` | `verdict=user-accepted review=blocking fault=<which, in a few words>`. Only after the user's yes to that fault, and never where the user merges it by hand: then the status stays red |
| Same change on a new commit | as before | as before, plus `carried=<first 7 of the old commit>` |

The description has at most 140 characters. Whoever posts and is not the reviewer adds for whom: `posted-for=reviewer`, or `posted-for=user` for a fault that the user accepted.

## Other cases
- **A doubt about data or security is open:** that is no pass. A failed verdict also holds for new commits, another pull request or another reviewer, until the fault is fixed, shown to be wrong, or accepted by the user.
- **A trifle** (a typo, a dead link): if you may push, repair it in a commit of its own; the builder, or whoever leads, looks at that difference. If not, hand back the exact words. The lead puts them in word for word, with nothing else in that commit, and posts for you; otherwise you look again. The status then goes on the new commit, never on the one before. Anything that changes what the result does goes back to the builder.
- **You are the builder at Tier 0:** name yourself as the reviewer with `tier=0`. Above Tier 0 a builder's own green status is no review: nobody merges on it.
- **An earlier pass stands there and you now find a real fault:** post `failure` over it.
- **You cannot post:** give the verdict and the full commit id to whoever started you. That agent may post it for you, word for word. It changes nothing in it, not even a fault it thinks is wrong.
- **The user accepts a fault after the reviewer has gone:** whoever got that yes posts `user-accepted`, with the reviewer's tier, name and own verdict (`review=blocking`) unchanged. The reviewer's report stays as it is.
- **The user merges in this project:** no status is needed, the report is enough. Only when GitHub holds the merge back for want of `agent-review`, post it.
- **CI is still running:** finish the review. Whoever merges waits for CI.
- **Do not commit the report to the branch** after the review. That makes a new version nobody has seen.
