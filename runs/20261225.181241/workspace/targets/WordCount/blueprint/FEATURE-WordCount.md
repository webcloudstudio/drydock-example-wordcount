---
drydock_blueprint_id: a58fd934-cf87-4112-a8f0-50ed0afa01db
drydock_core_id: a58fd934-cf87-4112-a8f0-50ed0afa01db
---
# FEATURE: WordCount

| Field | Value |
|---|---|
| Version | 20261225 V1 |
| Description | Counts words from strict UTF-8 standard input and rejects invalid invocations. |

## Purpose

Provide a root `wordcount.py` command that counts maximal nonempty runs of text separated only by ASCII space, tab, LF, CR, vertical tab, or form feed.

## Status

Ready.

## Trigger

A user runs `python3 wordcount.py` and pipes text to standard input.

## Sequence

1. Reject any command-line argument with exit code 2, empty standard output, and a concise diagnostic on standard error. Do this before reading or processing standard input.
2. Read standard input as bytes and decode it as strict UTF-8. If decoding fails, exit with code 3, empty standard output, and a concise diagnostic on standard error.
3. Count maximal nonempty runs separated only by the six specified ASCII characters. All other characters, including nonbreaking space, belong to words.
4. Write the decimal count followed by one LF, exit 0, and leave standard error empty.

Empty input and separator-only input each produce zero. A final newline does not change the count.

## Programmatic Acceptance

=== AC wordcount-cli-conformance ===
Intent: The root CLI follows the supplied cases for word counting, UTF-8 validation, and argument rejection.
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
=== END AC wordcount-cli-conformance ===

## User Acceptance

- None.

## Guardrails

- Use Python 3.11 and the standard library only.
- Keep the executable at the application root as `wordcount.py`.
- Compute the count from standard input; do not consult the grader or its cases.
