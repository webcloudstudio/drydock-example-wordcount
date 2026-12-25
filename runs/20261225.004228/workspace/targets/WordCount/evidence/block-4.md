# Evidence: Block 4 · Feature (block-4)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 2948
- execution id: -

## Stories built
- Run the full baseline suite as the terminal release gate. (terminal-verification) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 720)
- implements: VERIFICATION.md (SP 703)

## Pre-build acceptance observation
- GREEN (prepassed): 063ffc91-6efe-5329-8b1b-75ae2745c80b (VERIFICATION.md)
  intent: The complete baseline conformance suite runs unfiltered against the application and reports the result of every case.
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
- GREEN (prepassed): 7197a8f5-cd80-5ca8-9aaf-7f0078edf10d (VERIFICATION.md)
  intent: The project's own automated tests run through the POSIX test runner and pass.
  return code: 0
  stdout:
    test_entry_point_does_not_reference_sources_directory (tests.test_wordcount.ArchitectureTests.test_entry_point_does_not_reference_sources_directory) ... ok
    test_entry_point_exists_at_application_root (tests.test_wordcount.ArchitectureTests.test_entry_point_exists_at_application_root) ... ok
    test_entry_point_imports_only_standard_library (tests.test_wordcount.ArchitectureTests.test_entry_point_imports_only_standard_library) ... ok
    test_entry_point_counts_empty_input_as_zero (tests.test_wordcount.CommandLineTests.test_entry_point_counts_empty_input_as_zero) ... ok
    test_entry_point_counts_nbsp_and_line_separator_inside_words (tests.test_wordcount.CommandLineTests.test_entry_point_counts_nbsp_and_line_separator_inside_words) ... ok
    test_entry_point_counts_standard_input (tests.test_wordcount.CommandLineTests.test_entry_point_counts_standard_input) ... ok
    test_entry_point_counts_whitespace_only_as_zero (tests.test_wordcount.CommandLineTests.test_entry_point_counts_whitespace_only_as_zero) ... ok
    test_entry_point_rejects_argument_with_code_two (tests.test_wordcount.CommandLineTests.test_entry_point_rejects_argument_with_code_two) ... ok
    test_entry_point_rejects_invalid_utf8_with_code_three (tests.test_wordcount.CommandLineTests.test_entry_point_rejects_invalid_utf8_with_code_three) ... ok
    test_each_ascii_separator_splits_words (tests.test_wordcount.CountWordsTests.test_each_ascii_separator_splits_words) ... ok
    test_empty_string_has_no_words (tests.test_wordcount.CountWordsTests.test_empty_string_has_no_words) ... ok
    test_file_separator_and_nel_are_part_of_a_word (tests.test_wordcount.CountWordsTests.test_file_separator_and_nel_are_part_of_a_word) ... ok
    test_leading_and_trailing_separators_are_ignored (tests.test_wordcount.CountWordsTests.test_leading_and_trailing_separators_are_ignored) ... ok
    test_nbsp_is_part_of_a_word (tests.test_wordcount.CountWordsTests.test_nbsp_is_part_of_a_word) ... ok
    test_non_ascii_letters_form_words (tests.test_wordcount.CountWordsTests.test_non_ascii_letters_form_words) ... ok
    test_only_separators_has_no_words (tests.test_wordcount.CountWordsTests.test_only_separators_has_no_words) ... ok
    test_repeated_separators_do_not_create_empty_words (tests.test_wordcount.CountWordsTests.test_repeated_separators_do_not_create_empty_words) ... ok
    test_single_word_counts_one (tests.test_wordcount.CountWordsTests.test_single_word_counts_one) ... ok
    test_unicode_line_separator_is_part_of_a_word (tests.test_wordcount.CountWordsTests.test_unicode_line_separator_is_part_of_a_word) ... ok
    test_words_separated_by_single_space (tests.test_wordcount.CountWordsTests.test_words_separated_by_single_space) ... ok
    test_argument_is_rejected_with_usage_code (tests.test_wordcount.MainInProcessTests.test_argument_is_rejected_with_usage_code) ... ok
    test_empty_input_writes_zero (tests.test_wordcount.MainInProcessTests.test_empty_input_writes_zero) ... ok
    test_exactly_one_word (tests.test_wordcount.MainInProcessTests.test_exactly_one_word) ... ok
    test_invalid_utf8_is_rejected_with_decode_code (tests.test_wordcount.MainInProcessTests.test_invalid_utf8_is_rejected_with_decode_code) ... ok
    test_many_words_across_lines (tests.test_wordcount.MainInProcessTests.test_many_words_across_lines) ... ok
    test_output_is_decimal_with_single_lf (tests.test_wordcount.MainInProcessTests.test_output_is_decimal_with_single_lf) ... ok
    test_truncated_utf8_sequence_is_rejected (tests.test_wordcount.MainInProcessTests.test_truncated_utf8_sequence_is_rejected) ... ok
    
    ----------------------------------------------------------------------
    Ran 27 tests in 0.500s
    
    OK

## Post-build programmatic acceptance
- PASS: 063ffc91-6efe-5329-8b1b-75ae2745c80b (VERIFICATION.md)
  intent: The complete baseline conformance suite runs unfiltered against the application and reports the result of every case.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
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
- PASS: 7197a8f5-cd80-5ca8-9aaf-7f0078edf10d (VERIFICATION.md)
  intent: The project's own automated tests run through the POSIX test runner and pass.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    test_entry_point_does_not_reference_sources_directory (tests.test_wordcount.ArchitectureTests.test_entry_point_does_not_reference_sources_directory) ... ok
    test_entry_point_exists_at_application_root (tests.test_wordcount.ArchitectureTests.test_entry_point_exists_at_application_root) ... ok
    test_entry_point_imports_only_standard_library (tests.test_wordcount.ArchitectureTests.test_entry_point_imports_only_standard_library) ... ok
    test_entry_point_counts_empty_input_as_zero (tests.test_wordcount.CommandLineTests.test_entry_point_counts_empty_input_as_zero) ... ok
    test_entry_point_counts_nbsp_and_line_separator_inside_words (tests.test_wordcount.CommandLineTests.test_entry_point_counts_nbsp_and_line_separator_inside_words) ... ok
    test_entry_point_counts_standard_input (tests.test_wordcount.CommandLineTests.test_entry_point_counts_standard_input) ... ok
    test_entry_point_counts_whitespace_only_as_zero (tests.test_wordcount.CommandLineTests.test_entry_point_counts_whitespace_only_as_zero) ... ok
    test_entry_point_rejects_argument_with_code_two (tests.test_wordcount.CommandLineTests.test_entry_point_rejects_argument_with_code_two) ... ok
    test_entry_point_rejects_invalid_utf8_with_code_three (tests.test_wordcount.CommandLineTests.test_entry_point_rejects_invalid_utf8_with_code_three) ... ok
    test_each_ascii_separator_splits_words (tests.test_wordcount.CountWordsTests.test_each_ascii_separator_splits_words) ... ok
    test_empty_string_has_no_words (tests.test_wordcount.CountWordsTests.test_empty_string_has_no_words) ... ok
    test_file_separator_and_nel_are_part_of_a_word (tests.test_wordcount.CountWordsTests.test_file_separator_and_nel_are_part_of_a_word) ... ok
    test_leading_and_trailing_separators_are_ignored (tests.test_wordcount.CountWordsTests.test_leading_and_trailing_separators_are_ignored) ... ok
    test_nbsp_is_part_of_a_word (tests.test_wordcount.CountWordsTests.test_nbsp_is_part_of_a_word) ... ok
    test_non_ascii_letters_form_words (tests.test_wordcount.CountWordsTests.test_non_ascii_letters_form_words) ... ok
    test_only_separators_has_no_words (tests.test_wordcount.CountWordsTests.test_only_separators_has_no_words) ... ok
    test_repeated_separators_do_not_create_empty_words (tests.test_wordcount.CountWordsTests.test_repeated_separators_do_not_create_empty_words) ... ok
    test_single_word_counts_one (tests.test_wordcount.CountWordsTests.test_single_word_counts_one) ... ok
    test_unicode_line_separator_is_part_of_a_word (tests.test_wordcount.CountWordsTests.test_unicode_line_separator_is_part_of_a_word) ... ok
    test_words_separated_by_single_space (tests.test_wordcount.CountWordsTests.test_words_separated_by_single_space) ... ok
    test_argument_is_rejected_with_usage_code (tests.test_wordcount.MainInProcessTests.test_argument_is_rejected_with_usage_code) ... ok
    test_empty_input_writes_zero (tests.test_wordcount.MainInProcessTests.test_empty_input_writes_zero) ... ok
    test_exactly_one_word (tests.test_wordcount.MainInProcessTests.test_exactly_one_word) ... ok
    test_invalid_utf8_is_rejected_with_decode_code (tests.test_wordcount.MainInProcessTests.test_invalid_utf8_is_rejected_with_decode_code) ... ok
    test_many_words_across_lines (tests.test_wordcount.MainInProcessTests.test_many_words_across_lines) ... ok
    test_output_is_decimal_with_single_lf (tests.test_wordcount.MainInProcessTests.test_output_is_decimal_with_single_lf) ... ok
    test_truncated_utf8_sequence_is_rejected (tests.test_wordcount.MainInProcessTests.test_truncated_utf8_sequence_is_rejected) ... ok
    
    ----------------------------------------------------------------------
    Ran 27 tests in 0.450s
    
    OK

## Build summary
(no summary returned)
