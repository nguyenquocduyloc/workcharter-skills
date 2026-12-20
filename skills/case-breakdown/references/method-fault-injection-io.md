# Method: fault-injection-io

**Trigger:** A change adds or edits shell scripts, CI helpers, or tools invoking subprocesses, pipes, filesystem I/O, or network APIs.

## Procedure

1. List every external command, pipe stage, environment variable, file read/write, or network call invoked by the changed code.
2. Using monkeypatching, fake PATH shims, or temporary fixtures, inject 4–6 realistic faults: non-zero upstream exit code, empty/malformed output, missing/read-only file, timeout, or unexpected API status.
3. Assert the tool returns its documented non-zero exit code, avoids partial or corrupt writes, and emits an actionable error message.
4. Specifically test shell pipelines and error-handling flags in a disposable copy so upstream failures cannot be masked by trailing filters or counters.
5. Remove or revert the injected fault and confirm clean recovery: normal runs succeed, no partial or corrupt files linger, and exit codes reflect actual outcomes (builders retain tests; reviewers report failing cases without editing tracked files).

## Evidence

Fault-injection test cases with injected fault, observed exit code, and error output per case.

## Failure signal

Exit code 0 on an injected failure, unhandled crash where a clean refusal is required, partial corrupt output, or silent fallback to permissive behavior.
