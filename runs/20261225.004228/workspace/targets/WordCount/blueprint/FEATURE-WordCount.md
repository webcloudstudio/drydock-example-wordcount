---
drydock_blueprint_id: 9199137d-3cc8-4345-8af0-9e1f6c57e89d
drydock_core_id: 9199137d-3cc8-4345-8af0-9e1f6c57e89d
---
# FEATURE: Word Counting

| Field       | Value |
|-------------|-------|
| Version     | 20261224 V1 |
| Description | Count whitespace-delimited words read from standard input and write the decimal count. |

## Purpose

Read standard input as strict UTF-8, split it on the six ASCII separators (space, tab, LF, CR, VT, FF), and write the number of nonempty runs followed by one LF. Empty and separator-only input yield 0. A final newline does not change the count. Nonbreaking space and all other characters belong to words.

## Trigger

A user pipes text to `python3 wordcount.py`.

## Behavior

- Success: standard output is the decimal count and one LF; standard error is empty; exit code 0.
- Input that passes UTF-8 validation is counted by character runs, so `café naïve ☕` yields 3.

## Programmatic Acceptance

=== AC word-separators-count ===
Intent: Runs separated by each of the six ASCII separators are counted as separate words, and the count is written with one trailing LF.

import subprocess
import sys

payload = b"one two\tthree\nfour\rfive\x0bsix\x0cseven\n"
expected = 7
result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == 0
assert result.stderr == b""
text = result.stdout.decode("ascii")
lf = "\n"
assert text[-1:] == lf
assert int(text[:-1]) == expected
=== END AC word-separators-count ===

=== AC word-nbsp-in-word ===
Intent: A nonbreaking space does not separate words, so the two words joined by it are counted as one.

import subprocess
import sys

payload = "a\u00a0b c\n".encode("utf-8")
expected = 2
result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == 0
text = result.stdout.decode("ascii")
lf = "\n"
assert text[-1:] == lf
assert int(text[:-1]) == expected
=== END AC word-nbsp-in-word ===

=== AC word-empty-input ===
Intent: Empty standard input yields a count of zero.

import subprocess
import sys

payload = b""
expected = 0
result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == 0
assert result.stderr == b""
text = result.stdout.decode("ascii")
lf = "\n"
assert text[-1:] == lf
assert int(text[:-1]) == expected
=== END AC word-empty-input ===

=== AC word-separator-only-input ===
Intent: Input made only of the six separators yields a count of zero.

import subprocess
import sys

payload = b" \t\r\n\x0b\x0c "
expected = 0
result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == 0
assert result.stderr == b""
text = result.stdout.decode("ascii")
lf = "\n"
assert text[-1:] == lf
assert int(text[:-1]) == expected
=== END AC word-separator-only-input ===

=== AC word-utf8-multibyte ===
Intent: Valid multibyte UTF-8 text is counted by character runs, so accented words and a symbol each count as one word.

import subprocess
import sys

payload = "café naïve ☕\n".encode("utf-8")
expected = 3
result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
print(result.stdout, result.stderr)
assert result.returncode == 0
text = result.stdout.decode("ascii")
lf = "\n"
assert text[-1:] == lf
assert int(text[:-1]) == expected
=== END AC word-utf8-multibyte ===

=== AC word-final-newline ===
Intent: A trailing newline does not change the word count.

import subprocess
import sys

lf = "\n"
expected = 2

def run_count(payload):
    result = subprocess.run([sys.executable, "wordcount.py"], input=payload, capture_output=True)
    print(result.stdout, result.stderr)
    assert result.returncode == 0
    text = result.stdout.decode("ascii")
    assert text[-1:] == lf
    return int(text[:-1])

with_newline = run_count(b"one two\n")
without_newline = run_count(b"one two")
assert with_newline == expected
assert without_newline == expected
=== END AC word-final-newline ===

=== AC word-stdin-only ===
Intent: The program reads standard input and opens no file, so it contains no call to open a named file.

import ast
from pathlib import Path

tree = ast.parse(Path("wordcount.py").read_text(encoding="utf-8"))
opens = []
for node in ast.walk(tree):
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Name) and func.id == "open":
            opens.append(node.lineno)
        elif isinstance(func, ast.Attribute) and func.attr == "open":
            opens.append(node.lineno)
print(opens)
assert opens == []
=== END AC word-stdin-only ===

## User Acceptance

- None.

## Guardrails

- Application code must not import, read, or consult anything under `sources/`, the grader, or its cases.
- Standard input is the only input source; the program must not accept file arguments.
- Use Python 3.11 standard library only.
