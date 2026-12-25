# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-24
- resulting state: closed/failed
- story points (combined assembled cost): 3288
- execution id: 20261225.014330.354Z-0c2ce833

## Stories built
- Count words from standard input. (count-stdin) [story]

## Stories already verified
- Reject command-line arguments. (reject-arguments)
- Reject input that is not valid UTF-8. (reject-invalid-utf8)

## Stacked context
- stack: python_compact.md (SP 972)
- compass: COMPASS.md (SP 470)
- implements: FEATURE-WordCount.md (SP 436)
- context: cases.py (SP 149)
- context: ARCHITECTURE_compact.md (SP 106)
- stack: common_compact.md (SP 1079)

## Pre-build acceptance observation
- GREEN (prepassed): b814c52f-ae8c-5807-be76-4e9a4e03e115 (FEATURE-WordCount.md)
  intent: The application counts words using only the six specified ASCII separators. The supplied conformance cases for standard-input word counting pass, including empty input, separators, multiple lines, Unicode words, and non-ASCII separators.
  return code: 0
  stdout:
    B01
    B02
    B03
    B04
    B05
    B06
    B07
    B08

## Post-build programmatic acceptance
- UNVERIFIED: b814c52f-ae8c-5807-be76-4e9a4e03e115 (FEATURE-WordCount.md)
  intent: The application counts words using only the six specified ASCII separators. The supplied conformance cases for standard-input word counting pass, including empty input, separators, multiple lines, Unicode words, and non-ASCII separators.
  provisioning: not required
  error: excluded check: PREBUILD_PASSES empty-tree

## Failure
- summary: Refit governing set incomplete: every required criterion and governed gate must pass
- detail:
    No usable publication proof: every criterion passed without proving behavior and no independent governed gate passed. Excluded criteria: wordcount-delivery (b814c52f-ae8c-5807-be76-4e9a4e03e115): PREBUILD_PASSES

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- None

SUMMARY:
The existing implementation satisfies the word-count behavior. `sh bin/test.sh` passed all 8 tests, the scoped acceptance probe listed B01–B08, and `python3 sources/baseline.py .` passed all 8 baseline cases.

BLOCKERS:
- None
