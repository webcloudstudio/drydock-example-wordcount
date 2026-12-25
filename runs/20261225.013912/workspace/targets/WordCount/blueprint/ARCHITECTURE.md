---
drydock_blueprint_id: 4539b4dc-4505-4f5a-a38f-310f41e2793e
drydock_core_id: 4539b4dc-4505-4f5a-a38f-310f41e2793e
---
# Architecture: WordCount CLI

| Field | Value |
|---|---|
| Version | 20261225 V1 |
| Description | Defines the standard-library command-line application and its test entry point. |

## Intent

The application is a Python 3.11 command-line program. Its entry point is `wordcount.py` at the application root; it reads standard input and writes its result to standard output.

## Module Ownership

| Module | Owns |
|---|---|
| `wordcount.py` | The command-line entry point and word-count behavior. |
| `bin/test.sh` | The POSIX entry point for the automated project tests. |
| `tests/` | Automated tests for the application. |
| `sources/` | The supplied conformance kit; these files remain unchanged. |

The application uses only the Python standard library. `bin/test.sh` runs the automated project tests.

## Programmatic Acceptance

=== AC architecture-entrypoint ===
Intent: The root entry point accepts piped text and completes successfully with an empty input.
Requires: executable=python3; scope=test

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input=b"",
    capture_output=True,
)
assert result.returncode == 0
=== END AC architecture-entrypoint ===

## User Acceptance

- None.

## Guardrails

- Use Python 3.11 and the standard library only.
- Provide `wordcount.py` at the application root and `bin/test.sh` as a POSIX shell script.
- Keep all files under `sources/` unchanged.
