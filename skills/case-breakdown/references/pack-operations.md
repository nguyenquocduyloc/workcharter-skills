# Pack: operations

Load this pack only when its trigger in [selection](selection.md) fires. Record material cases as defined in [cases](cases.md).

## `operations.dependencies` — Dependencies and shortfalls

- What happens when an external service, tool, repository or upstream artifact fails, stalls or returns partial output?
- Are shortfalls of time, money, people, context budget or quota handled with explicit stops rather than silent degradation?
- Are packaging, path layout and discovery assumptions satisfied (for example, flat reference paths where tooling scans one level)?

## `operations.timing` — Timing, ordering and staleness

- What breaks if an action runs too early, too late, twice (replay/idempotency), out of order or concurrently?
- Can state change between check and action (time-of-check to time-of-use) or leave a previously approved head or record stale?
- After a baseline or plan freezes, are silent in-place edits prevented in favour of append-and-report updates?

## `operations.transition` — Transition and compatibility

- What happens to existing consumers, generated artifacts, indexes or in-flight work during rollout or upgrade?
- Are migrations, coexistence windows and removals of old formats backward-compatible or cleanly gated?

## `operations.irreversibility` — Irreversibility, pause and exit

- Which steps cannot be undone (deletions, pushes, external side effects, grants), and where is the explicit pause, rollback, appeal or exit gate?
- Does a fallback or emergency stop exist if the rollout goes wrong mid-flight?

## `operations.recovery` — Detection and recovery

- How is a silent failure, drift or partial write detected quickly?
- Is there an audit trail recording who acted, what changed and why, enough to diagnose and recover cleanly?
