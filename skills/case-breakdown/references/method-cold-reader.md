# Method: cold-reader

**Trigger:** Follow [review method selection](selection.md#review-methods) and the trusted project's review policy. Run once per pull request, before the first review or Tier 0 finish, and after a fix repeat only what the fix could affect.

## Procedure

1. Start a fresh session with no shared conversation history, no brief, and no plan summary (at Tier 0, a fresh session of the same model).
2. Provide only the changed files (or rendered rule/doc/skill files on the head) and ask the reader to paraphrase what the rules require into concrete decisions and actions.
3. Ask the cold reader to flag any ambiguous conditional, undefined term, missing prerequisite, or unclear stop/escalation path.
4. Compare the cold reader's concrete paraphrase against the brief, confirmed plan, and intended rules, and record the version it read.
5. Treat real mismatches as findings: at Tier 0 the builder fixes them before finishing; at Tiers 1 and 2 the reviewer reports them before the main review begins.

## Evidence

Cold-reader decision paraphrase and explicit comparison noting matches and mismatches against the brief and plan.

## Failure signal

Any mismatch where a fresh reader infers a different obligation, threshold, or routing step than the brief or plan intended, or cannot execute a step without hidden context.
