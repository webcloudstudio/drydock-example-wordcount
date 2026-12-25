# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 4887
- execution id: 20261225.004559.019Z-67ca6960

## Stories built
- Reject invalid UTF-8 input and unexpected command-line arguments. (input-validation) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 720)
- implements: FEATURE-InputValidation.md (SP 1132)
- context: ARCHITECTURE.md (SP 1479)

## Pre-build acceptance observation
- GREEN (prepassed): ba230423-1660-5051-beb9-e36ac22d8797 (FEATURE-InputValidation.md)
  intent: Standard input containing bytes that are not valid UTF-8 is rejected with exit code 3 and writes nothing to standard output.
  return code: 0
  stdout:
    b'' b"error: standard input is not valid UTF-8: 'utf-8' codec can't decode byte 0xff in position 3: invalid start byte\n"
- GREEN (prepassed): 03b367f8-e38d-5a06-8496-6a09134869e1 (FEATURE-InputValidation.md)
  intent: Standard input containing an encoded UTF-16 surrogate, which strict UTF-8 forbids, is rejected with exit code 3 and writes nothing to standard output.
  return code: 0
  stdout:
    b'' b"error: standard input is not valid UTF-8: 'utf-8' codec can't decode byte 0xed in position 3: invalid continuation byte\n"
- GREEN (prepassed): 7b0978d5-6f0b-51af-8e89-d1e6c8fc95b5 (FEATURE-InputValidation.md)
  intent: A command-line argument is rejected with exit code 2 and writes nothing to standard output.
  return code: 0
  stdout:
    b'' b'usage: python3 wordcount.py (reads standard input; takes no arguments)\n'
- GREEN (prepassed): 72d7dfe5-43b7-5784-9c44-19c2e7419900 (FEATURE-InputValidation.md)
  intent: A help flag is treated as an unexpected argument, so it is rejected with exit code 2 and writes nothing to standard output.
  return code: 0
  stdout:
    b'' b'usage: python3 wordcount.py (reads standard input; takes no arguments)\n'

## Post-build programmatic acceptance
- PASS: ba230423-1660-5051-beb9-e36ac22d8797 (FEATURE-InputValidation.md)
  intent: Standard input containing bytes that are not valid UTF-8 is rejected with exit code 3 and writes nothing to standard output.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    b'' b"error: standard input is not valid UTF-8: 'utf-8' codec can't decode byte 0xff in position 3: invalid start byte\n"
- PASS: 03b367f8-e38d-5a06-8496-6a09134869e1 (FEATURE-InputValidation.md)
  intent: Standard input containing an encoded UTF-16 surrogate, which strict UTF-8 forbids, is rejected with exit code 3 and writes nothing to standard output.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    b'' b"error: standard input is not valid UTF-8: 'utf-8' codec can't decode byte 0xed in position 3: invalid continuation byte\n"
- UNVERIFIED: 7b0978d5-6f0b-51af-8e89-d1e6c8fc95b5 (FEATURE-InputValidation.md)
  intent: A command-line argument is rejected with exit code 2 and writes nothing to standard output.
  provisioning: not required
  error: excluded check: PREBUILD_PASSES empty-tree
- UNVERIFIED: 72d7dfe5-43b7-5784-9c44-19c2e7419900 (FEATURE-InputValidation.md)
  intent: A help flag is treated as an unexpected argument, so it is rejected with exit code 2 and writes nothing to standard output.
  provisioning: not required
  error: excluded check: PREBUILD_PASSES empty-tree

## Build summary
The implementation and tests for this block already exist in the working tree. I'll run the project's test runner and the four declared acceptance checks to confirm they pass as-is.The block's behavior was already implemented and tested in this working tree, so I made no changes.

Checks I ran:
- `sh bin/test.sh`: 27 unittest tests, all passed, exit 0.
- Manual runs of the four declared acceptance scenarios, each read back by exit code and stdout:
  - Invalid UTF-8 `ok \xff\xfe`: exit 3, empty stdout, diagnostic on stderr only.
  - Encoded surrogate `ok \xed\xa0\x80`: exit 3, empty stdout.
  - Argument `extra`: exit 2, empty stdout.
  - Argument `--help`: exit 2, empty stdout.
- `python3 sources/baseline.py .`: 8 passed, 0 failed, exit 0.
- `git status` is clean, so `sources/` is untouched.

I ran the four acceptance scenarios by hand, not through Drydock's acceptance runner, so the runner's own verdict is still to come.

RESULT: SUCCESS

FILES CHANGED:
- (none)

SUMMARY:
`wordcount.py` already rejects any command-line argument with exit 2 and empty stdout before reading stdin. It decodes stdin with strict UTF-8 and returns exit 3 with empty stdout on failure, writing the diagnostic to stderr only. Strict decoding rejects encoded surrogates, so no special case is needed. The existing `tests/test_wordcount.py` already covers these paths by exit code and by read-back stdout, and it passes under `sh bin/test.sh`. No files needed changing for this block.

BLOCKERS:
- None.
