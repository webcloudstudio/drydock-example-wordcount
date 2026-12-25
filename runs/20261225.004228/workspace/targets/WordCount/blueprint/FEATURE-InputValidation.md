---
drydock_blueprint_id: 5e4bc764-385d-47a4-beb4-966e6183ab25
drydock_core_id: 5e4bc764-385d-47a4-beb4-966e6183ab25
---
# FEATURE: Input Validation

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | Reject invalid UTF-8 standard input and any command-line argument without writing to standard output. |

## Purpose

Guard the counter against undecodable input and unexpected arguments. Rejections write nothing to standard output and report the declared exit code.

## Trigger

A user runs `python3 wordcount.py` with any argument, or pipes bytes that are not strict UTF-8.

## Behavior

- Any command-line argument: exit code 2, empty standard output.
- Standard input that is not strict UTF-8: exit code 3, empty standard output, diagnostics on standard error only.
- The wording of diagnostics is not specified and is not asserted.

## Programmatic Acceptance

=== AC valid-invalid-utf8 ===
Intent: Standard input containing bytes that are not valid UTF-8 is rejected with exit code 3 and writes nothing to standard output.

import subprocess
import sys

payload = b"ok \xff\xfe"
rejection = 3
result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == rejection
assert result.stdout == b""
=== END AC valid-invalid-utf8 ===

=== AC valid-surrogate-utf8 ===
Intent: Standard input containing an encoded UTF-16 surrogate, which strict UTF-8 forbids, is rejected with exit code 3 and writes nothing to standard output.

import subprocess
import sys

payload = b"ok \xed\xa0\x80"
rejection = 3
result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == rejection
assert result.stdout == b""
=== END AC valid-surrogate-utf8 ===

=== AC valid-argument-rejected ===
Intent: A command-line argument is rejected with exit code 2 and writes nothing to standard output.

import subprocess
import sys

payload = b"x"
rejection = 2
result = subprocess.run([sys.executable, "wordcount.py", "extra"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == rejection
assert result.stdout == b""
=== END AC valid-argument-rejected ===

=== AC valid-help-argument ===
Intent: A help flag is treated as an unexpected argument, so it is rejected with exit code 2 and writes nothing to standard output.

import subprocess
import sys

payload = b"x"
rejection = 2
result = subprocess.run([sys.executable, "wordcount.py", "--help"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == rejection
assert result.stdout == b""
=== END AC valid-help-argument ===

## User Acceptance

- None.

## Guardrails

- Rejections must never write to standard output.
- Diagnostics go to standard error only.
- Use Python 3.11 standard library only.
