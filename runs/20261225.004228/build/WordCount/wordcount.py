#!/usr/bin/env python3
"""Count words read from standard input.

Usage: ``python3 wordcount.py`` with no arguments; the input is read from standard input.

A word is a maximal run of characters that are not one of the six ASCII separators:
space, tab, LF, CR, VT, and FF. Other Unicode whitespace (for example NBSP or U+2028)
is part of a word.

Exit codes:

* ``0`` success; standard output is the decimal count and one LF.
* ``2`` any command-line argument was given; nothing is read or written to standard output.
* ``3`` standard input is not valid UTF-8; nothing is written to standard output.
"""

from __future__ import annotations

import re
import sys
from typing import BinaryIO, Sequence

EXIT_OK = 0
EXIT_USAGE = 2
EXIT_DECODE = 3

_WORD = re.compile(r"[^ \t\n\r\x0b\x0c]+")


def count_words(text: str) -> int:
    """Return the number of words in ``text`` using the six ASCII separators."""
    return sum(1 for _ in _WORD.finditer(text))


def main(
    argv: Sequence[str] | None = None,
    stdin: BinaryIO | None = None,
    stdout: BinaryIO | None = None,
    stderr: BinaryIO | None = None,
) -> int:
    """Run the word counter and return the process exit code."""
    args = list(sys.argv[1:] if argv is None else argv)
    in_stream = sys.stdin.buffer if stdin is None else stdin
    out_stream = sys.stdout.buffer if stdout is None else stdout
    err_stream = sys.stderr.buffer if stderr is None else stderr

    if args:
        err_stream.write(b"usage: python3 wordcount.py (reads standard input; takes no arguments)\n")
        err_stream.flush()
        return EXIT_USAGE

    data = in_stream.read()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        err_stream.write(f"error: standard input is not valid UTF-8: {exc}\n".encode("utf-8"))
        err_stream.flush()
        return EXIT_DECODE

    out_stream.write(f"{count_words(text)}\n".encode("ascii"))
    out_stream.flush()
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
