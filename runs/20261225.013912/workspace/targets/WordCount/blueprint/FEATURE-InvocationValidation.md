---
drydock_blueprint_id: 9a4fb210-1479-46eb-a87b-c1a2564ab49f
drydock_core_id: 9a4fb210-1479-46eb-a87b-c1a2564ab49f
---
# Feature: Invocation Validation

| Field | Value |
|---|---|
| Version | 20261225 V1 |
| Description | Rejects invocations that supply command-line arguments. |
| Depends On | ARCHITECTURE.md |

## Purpose

Reject any supplied command-line argument with exit code 2 and empty standard output.

## Trigger

The program is invoked with one or more command-line arguments.

## Sequence

1. Detect supplied arguments.
2. Write any diagnostic to standard error.
3. Exit with code 2 and empty standard output.

## Programmatic Acceptance

=== AC invocation-rejects-arguments ===
Intent: Supplying an argument is rejected with exit code 2 and empty standard output.
Requires: executable=python3; scope=test

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py", "extra"],
    input=b"x",
    capture_output=True,
)
assert result.returncode == 2
assert result.stdout == b""
=== END AC invocation-rejects-arguments ===

## User Acceptance

- None.

## Guardrails

- Any supplied command-line argument is rejected with exit code 2.
- Rejection leaves standard output empty.
