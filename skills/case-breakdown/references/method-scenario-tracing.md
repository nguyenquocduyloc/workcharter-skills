# Method: scenario-tracing

**Trigger:** A change adds or edits rule, policy, or permission text, or changes branching conditions or multi-step handoffs in charters, skills, or workflows.

## Procedure

1. Extract the actors, preconditions, triggers, and exit paths introduced or altered by the changed prose.
2. Trace 3–5 concrete execution scenarios end-to-end through the changed text, covering the happy path, a missing prerequisite, mid-flight failure or handoff, and a boundary case.
3. For rule, policy, or permission text, trace who may take each allowed action, including whether the same actor can perform, review, and approve the work.
4. Where credentials are in scope, trace all credential operations (create, change, disable, revoke), including operations the text leaves implicit.
5. Where delegation is in scope, trace whether a delegate can reach an action reserved to the principal or gated by a milestone under the changed wording.
6. At each step, verify which file owns the action, what command or artifact proves completion, and what happens if the precondition fails.
7. Cross-check referenced files, roles, and statuses against neighboring rules on the default branch for hidden contradictions or dead ends.
8. Record any ambiguous branch, circular handoff, missing failure path, self-approval, action by an unauthorized actor, unguarded credential operation, or delegate overreach as a finding with the concrete trace.

## Evidence

Traced scenarios (inputs, step path, owning role/file, outcome) covering normal and failure paths.

## Failure signal

Any scenario reaching an undefined state, conflicting obligations between files, or an action with no clear owner or failure exit. Any scenario allowing self-approval, action by an unauthorized actor, an unguarded credential operation, or delegate overreach.
