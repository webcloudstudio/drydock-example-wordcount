---
drydock_blueprint_id: ffe9e8a8-e3b3-431b-99cf-6c3068f2536b
drydock_core_id: ffe9e8a8-e3b3-431b-99cf-6c3068f2536b
---
# FEATURE: Automated Tests

| Field | Value |
|---|---|
| Version | 20261225 V1 |
| Description | Provides a POSIX command for running the project's automated tests. |

## Purpose

Provide `sh bin/test.sh` to run the project's automated tests and return zero when they pass.

## Status

Ready.

## Trigger

A user runs `sh bin/test.sh` from the application root.

## Sequence

1. Run the project's automated tests using Python 3.11 standard-library tooling.
2. Exit zero when the tests pass.

## Programmatic Acceptance

=== AC automated-test-command ===
Intent: The POSIX test command runs the project's automated tests successfully.

import subprocess

result = subprocess.run(
    ["sh", "bin/test.sh"],
    capture_output=True,
    text=True,
)
print(result.stdout)
print(result.stderr, file=__import__("sys").stderr)
assert result.returncode == 0
=== END AC automated-test-command ===

## User Acceptance

- None.

## Guardrails

- Use POSIX `sh` for `bin/test.sh`.
- Keep the test command within Python 3.11 standard-library-only project constraints.
