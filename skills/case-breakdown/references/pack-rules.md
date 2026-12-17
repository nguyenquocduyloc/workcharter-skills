# Pack: rules

Load this pack only when its trigger in [selection](selection.md) fires. Record material blocker or major cases in the table format and rules defined in [cases](cases.md).

## `rules.conflicts` — Conflicts, precedence and missing outcomes

- Where two or more rules, permissions or defaults match the same input, which one wins, and is that precedence stated in one authoritative place?
- What happens when no rule matches (the missing, fallback or default outcome) — does it fail closed rather than silently permitting or dropping work?
- Do interacting pairs of rules (for example, an allow rule plus a size limit, or a retry rule plus a timeout) combine to produce an unintended outcome?
- Can an exception, override or local config contradict a standing rule without an explicit precedence link?

## `rules.boundaries` — Boundaries, counts and scale

- What happens at zero, one, empty, whitespace-only or missing inputs?
- What happens at the exact minimum, the exact maximum and just past a limit (off-by-one, `N - 1`, `N`, `N + 1`)?
- How are duplicates (repeated IDs, keys, rows or invocations) detected and rejected or deduplicated?
- What breaks when counts, nesting or sizes scale by 10x or 100x (quotas, pagination, truncation, split gates)?
- Are numeric or date comparisons explicit on inclusivity (`<` vs `<=`), timezone, rounding and overflow?

## `rules.checker` — Checkers, rubrics and validators

- What is the checker's threat assumption: can a malformed, partial, out-of-order or adversarial input exploit a loophole?
- What is the false-accept failure mode (passing something broken, stale or out of contract) and its consequence?
- What is the false-reject failure mode (blocking valid work or forcing noisy workarounds)?
- Are negative tests or mutation checks paired with positive assertions so a deleted or negated rule actually fails?
- Does the check evaluate derived behaviour rather than trusting self-reported flags, counts or filenames?
- Does a pipeline or shell check avoid masking exit codes (for example, no trailing counting pipe)?
