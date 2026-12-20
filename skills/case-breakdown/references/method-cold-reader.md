# Method: cold-reader

**Trigger:** Runs once per pull request at every tier (never repeated on fix rounds), whenever a change modifies rule text, documentation, or skill text: at Tier 0 (no independent reviewer) the builder or orchestrator runs it before finishing; at Tiers 1 and 2 it runs once before the first review and reuses its recorded comparison on fixes. Also run it for any same-model Tier 2 review.

## Procedure

1. Start a fresh session with no shared conversation history, no brief, and no plan summary (at Tier 0, a fresh session of the same model).
2. Provide only the changed files (or rendered rule/doc/skill files on the head) and ask the reader to paraphrase what the rules require into concrete decisions and actions.
3. Ask the cold reader to flag any ambiguous conditional, undefined term, missing prerequisite, or unclear stop/escalation path.
4. Compare the cold reader's concrete paraphrase against the brief, confirmed plan, and intended rules, and reuse that recorded comparison on fix rounds.
5. Treat real mismatches as findings: at Tier 0 the builder fixes them before finishing; at Tiers 1 and 2 the reviewer reports them before the main review begins.

## Evidence

Cold-reader decision paraphrase and explicit comparison noting matches and mismatches against the brief and plan.

## Failure signal

Any mismatch where a fresh reader infers a different obligation, threshold, or routing step than the brief or plan intended, or cannot execute a step without hidden context.
