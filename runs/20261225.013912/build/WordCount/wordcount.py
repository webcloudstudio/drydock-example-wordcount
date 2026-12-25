#!/usr/bin/env python3
"""Count words separated by the six ASCII whitespace characters."""

import re
import sys


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    if arguments:
        return 2
    try:
        text = sys.stdin.buffer.read().decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return 3
    words = re.findall(r"[^ \t\n\r\v\f]+", text)
    sys.stdout.write(f"{len(words)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
