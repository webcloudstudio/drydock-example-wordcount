---
drydock_blueprint_id: 540c0df9-2b63-4525-8089-0acbb8ff88a0
drydock_core_id: 540c0df9-2b63-4525-8089-0acbb8ff88a0
---
# Feature: Conformance Verification

| Field | Value |
|---|---|
| Version | 20261225 V1 |
| Description | Verifies the application against the complete supplied conformance suite. |
| Depends On | ARCHITECTURE.md, FEATURE-WordCount.md, FEATURE-InvocationValidation.md, FEATURE-UTF8Validation.md |

## Purpose

Run the supplied eight-case suite against the root application entry point and preserve the suite assets.

## Trigger

The complete project conformance check is run.

## Sequence

1. Invoke `python3 sources/baseline.py .` from the application root.
2. Allow the supplied baseline, cases, and harness to assess the executable.
3. Pass the verification check only when every supplied case passes.

## Programmatic Acceptance

=== AC verification-full-suite ===
Intent: All supplied word count, UTF-8, and argument checks pass against the application.
Suite: full

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/baseline.py", "."],
    capture_output=True,
    text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC verification-full-suite ===

=== AC verification-test-entrypoint ===
Intent: The POSIX automated test entry point completes successfully.
Requires: executable=sh; scope=test

import subprocess

result = subprocess.run(
    ["sh", "bin/test.sh"],
    capture_output=True,
    text=True,
)
print(result.stdout)
print(result.stderr, file=__import__("sys").stderr)
assert result.returncode == 0
=== END AC verification-test-entrypoint ===

## User Acceptance

- None.

## Guardrails

- Preserve `sources/baseline.py`, `sources/cases.py`, and `sources/harness.py` unchanged.
- The full suite is run from the application root as `python3 sources/baseline.py .`.
