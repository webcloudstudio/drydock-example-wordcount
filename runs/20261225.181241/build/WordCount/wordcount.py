#!/usr/bin/env python3
"""Count words separated by the six ASCII whitespace characters."""

import sys


def main() -> int:
    if len(sys.argv) != 1:
        print("wordcount.py accepts no arguments", file=sys.stderr)
        return 2

    try:
        text = sys.stdin.buffer.read().decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        print("standard input is not valid UTF-8", file=sys.stderr)
        return 3

    separators = " \t\n\r\v\f"
    count = 0
    in_word = False
    for character in text:
        if character in separators:
            in_word = False
        elif not in_word:
            count += 1
            in_word = True

    sys.stdout.write(f"{count}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
