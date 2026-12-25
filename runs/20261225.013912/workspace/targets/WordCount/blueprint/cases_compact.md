<!-- Compacted from cases.py sha256=15dbf277068837b39ca9f545e9ebcdcd86f30404b1c62748b86a79016b4a3899 on 2026-12-24 by drydock build agent -->

- Entry point: `wordcount.py`.
- Read input as bytes and validate strict UTF-8.
- Split words only on ASCII space, tab, LF, CR, vertical tab, and form feed. Non-ASCII separators remain part of words.
- Success: exit 0, print the decimal word count and LF, with empty stderr.
- Invalid UTF-8: exit 3 and empty stdout.
- Any command-line argument: exit 2 and empty stdout.
