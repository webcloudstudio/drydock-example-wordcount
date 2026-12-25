<!-- Compacted from ARCHITECTURE.md sha256=f859f2ec5dc59fc871aeb1849802569d2a031d108f6f54d45dc255795bfb5253 on 2026-12-24 by drydock build agent -->

- Python 3.11 standard-library CLI; root entry point: `wordcount.py`.
- The CLI reads standard input and writes its result to standard output.
- `bin/test.sh` is the POSIX test entry point; automated tests live under `tests/`.
- Keep all files under `sources/` unchanged.
