---
drydock_blueprint_id: 362bdd92-13d7-4340-b427-c45b5465e34e
drydock_core_id: 362bdd92-13d7-4340-b427-c45b5465e34e
---
# Feature: UTF-8 Validation

| Field | Value |
|---|---|
| Version | 20261225 V1 |
| Description | Rejects standard input that is not valid UTF-8. |
| Depends On | ARCHITECTURE.md |

## Purpose

Decode standard input as strict UTF-8 and reject invalid bytes with exit code 3 and empty standard output.

## Trigger

Standard input contains bytes that are not valid UTF-8.

## Sequence

1. Read standard input bytes.
2. Decode them as strict UTF-8.
3. On a decoding failure, write any diagnostic to standard error and exit with code 3 without writing to standard output.

## Programmatic Acceptance

=== AC utf8-rejects-invalid-input ===
Intent: Invalid UTF-8 input is rejected with exit code 3 and empty standard output.
Requires: executable=python3; scope=test

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input=b"\xff",
    capture_output=True,
)
assert result.returncode == 3
assert result.stdout == b""
=== END AC utf8-rejects-invalid-input ===

## User Acceptance

- None.

## Guardrails

- Decode input as strict UTF-8.
- Invalid UTF-8 is rejected with exit code 3 and empty standard output.
