# Method: stride-trust-boundary

**Trigger:** A change touches CI workflows, shell scripts, merge guards, permissions, subprocess invocations, graders, parsers, validators, path matchers, or code consuming untrusted inputs (PR metadata, fork diffs, issue text, template data).

## Procedure

1. Write a 3–5 line data flow listing untrusted inputs, trust boundaries, privileged sinks (shell, git, forge CLI, template execution, secrets), and outputs.
2. Walk STRIDE across each boundary crossing: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege.
3. For each applicable threat, name the concrete attack vector and the existing or missing control (`file:line`).
4. Verify that enforcement controls execute from trusted code/branches rather than untrusted PR or input state.
5. Link every mitigated medium/high threat to an automated test or static check.

## Evidence

Trust-boundary data flow plus 6-row STRIDE table naming concrete attack paths, controls, and verifying checks.

## Failure signal

Any unmitigated Spoofing, Tampering, Info disclosure, or Elevation threat across a boundary, or a control reading rules/scripts from untrusted state.
