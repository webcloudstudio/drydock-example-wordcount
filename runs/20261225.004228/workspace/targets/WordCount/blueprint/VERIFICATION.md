---
drydock_blueprint_id: cf7266f3-df10-4545-86a5-0f9041ae79c6
drydock_core_id: cf7266f3-df10-4545-86a5-0f9041ae79c6
---
# FEATURE: Release Verification

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | Terminal release gate that runs the complete baseline suite and the project test runner against the finished application. |

## Purpose

Confirm the finished application against the full authoritative conformance suite and the project's own automated tests. This is the terminal story and runs after every implementation story.

## Trigger

Build completion, after word counting and input validation are both built.

## Behavior

- The full baseline suite runs unfiltered with `python3 sources/baseline.py .` from the application root and must exit 0.
- The project test runner `sh bin/test.sh` must exit 0.

## Programmatic Acceptance

=== AC verify-full-suite ===
Intent: The complete baseline conformance suite runs unfiltered against the application and reports the result of every case.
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
=== END AC verify-full-suite ===

=== AC verify-bin-test ===
Intent: The project's own automated tests run through the POSIX test runner and pass.

import subprocess

result = subprocess.run(["sh", "bin/test.sh"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC verify-bin-test ===

## User Acceptance

- None.

## Guardrails

- The terminal gate must run the complete suite unfiltered and must not skip, edit, or re-type any case.
- Keep all files under `sources/` unchanged.
