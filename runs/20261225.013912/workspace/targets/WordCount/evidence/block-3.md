# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 4764
- execution id: -

## Stories built
- Verify all supplied conformance cases. (verify-suite) [story]

## Acceptance tooling authorization
- VERIFICATION.md#278cfeb9-8ea6-543a-b3ff-e69d7c89124c: executable=sh; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 972)
- compass: COMPASS.md (SP 470)
- implements: VERIFICATION.md (SP 475)
- context: baseline.py (SP 76)
- context: cases.py (SP 149)
- context: harness.py (SP 1506)
- stack: common_compact.md (SP 1079)

## Pre-build acceptance observation
- GREEN (prepassed): 88bd4e4c-d7d2-5fd8-90bf-00b9970cf0cc (VERIFICATION.md)
  intent: All supplied word count, UTF-8, and argument checks pass against the application.
  return code: 0
  stdout:
    PASS B01
    PASS B02
    PASS B03
    PASS B04
    PASS B05
    PASS B06
    PASS B07
    PASS B08
    8 passed, 0 failed
- GREEN (prepassed): 278cfeb9-8ea6-543a-b3ff-e69d7c89124c (VERIFICATION.md)
  intent: The POSIX automated test entry point completes successfully.
  return code: 0
  stderr:
    test_adjacent_non_ascii_separators_stay_inside_words (test_wordcount.WordCountCliTests.test_adjacent_non_ascii_separators_stay_inside_words) ... ok
    test_arguments_return_usage_error_status (test_wordcount.WordCountCliTests.test_arguments_return_usage_error_status) ... ok
    test_ascii_separators_split_maximal_runs (test_wordcount.WordCountCliTests.test_ascii_separators_split_maximal_runs) ... ok
    test_empty_input_prints_zero (test_wordcount.WordCountCliTests.test_empty_input_prints_zero) ... ok
    test_invalid_utf8_returns_decode_error_status (test_wordcount.WordCountCliTests.test_invalid_utf8_returns_decode_error_status) ... ok
    test_single_word_without_trailing_newline (test_wordcount.WordCountCliTests.test_single_word_without_trailing_newline) ... ok
    test_unicode_whitespace_other_than_ascii_remains_in_words (test_wordcount.WordCountCliTests.test_unicode_whitespace_other_than_ascii_remains_in_words) ... ok
    test_whitespace_only_input_prints_zero (test_wordcount.WordCountCliTests.test_whitespace_only_input_prints_zero) ... ok
    
    ----------------------------------------------------------------------
    Ran 8 tests in 0.482s
    
    OK

## Post-build programmatic acceptance
- PASS: 88bd4e4c-d7d2-5fd8-90bf-00b9970cf0cc (VERIFICATION.md)
  intent: All supplied word count, UTF-8, and argument checks pass against the application.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not requested
  return code: 0
  stdout:
    PASS B01
    PASS B02
    PASS B03
    PASS B04
    PASS B05
    PASS B06
    PASS B07
    PASS B08
    8 passed, 0 failed
- PASS: 278cfeb9-8ea6-543a-b3ff-e69d7c89124c (VERIFICATION.md)
  intent: The POSIX automated test entry point completes successfully.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not requested
  return code: 0
  stderr:
    test_adjacent_non_ascii_separators_stay_inside_words (test_wordcount.WordCountCliTests.test_adjacent_non_ascii_separators_stay_inside_words) ... ok
    test_arguments_return_usage_error_status (test_wordcount.WordCountCliTests.test_arguments_return_usage_error_status) ... ok
    test_ascii_separators_split_maximal_runs (test_wordcount.WordCountCliTests.test_ascii_separators_split_maximal_runs) ... ok
    test_empty_input_prints_zero (test_wordcount.WordCountCliTests.test_empty_input_prints_zero) ... ok
    test_invalid_utf8_returns_decode_error_status (test_wordcount.WordCountCliTests.test_invalid_utf8_returns_decode_error_status) ... ok
    test_single_word_without_trailing_newline (test_wordcount.WordCountCliTests.test_single_word_without_trailing_newline) ... ok
    test_unicode_whitespace_other_than_ascii_remains_in_words (test_wordcount.WordCountCliTests.test_unicode_whitespace_other_than_ascii_remains_in_words) ... ok
    test_whitespace_only_input_prints_zero (test_wordcount.WordCountCliTests.test_whitespace_only_input_prints_zero) ... ok
    
    ----------------------------------------------------------------------
    Ran 8 tests in 0.478s
    
    OK

## Build summary
(no summary returned)
