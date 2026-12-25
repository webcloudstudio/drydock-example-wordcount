"""Behavior tests for wordcount.py.

Every behavioral test runs the program as a subprocess, feeds bytes on standard input,
and reads back the exit status and the bytes on standard output and standard error.
"""

from __future__ import annotations

import ast
import io
import subprocess
import sys
import unittest
from pathlib import Path

import wordcount

APP_ROOT = Path(__file__).resolve().parent.parent
ENTRY = APP_ROOT / "wordcount.py"


def run_cli(stdin: bytes, args: list[str] | None = None) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(ENTRY), *(args or [])],
        input=stdin,
        capture_output=True,
        cwd=APP_ROOT,
        timeout=30,
    )


def run_in_process(stdin: bytes, args: list[str] | None = None) -> tuple[int, bytes, bytes]:
    out, err = io.BytesIO(), io.BytesIO()
    code = wordcount.main(args or [], stdin=io.BytesIO(stdin), stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


class CountWordsTests(unittest.TestCase):
    def test_empty_string_has_no_words(self) -> None:
        self.assertEqual(wordcount.count_words(""), 0)

    def test_only_separators_has_no_words(self) -> None:
        self.assertEqual(wordcount.count_words(" \t\n\r\x0b\x0c  \n"), 0)

    def test_single_word_counts_one(self) -> None:
        self.assertEqual(wordcount.count_words("alpha"), 1)

    def test_words_separated_by_single_space(self) -> None:
        self.assertEqual(wordcount.count_words("alpha beta"), 2)

    def test_repeated_separators_do_not_create_empty_words(self) -> None:
        self.assertEqual(wordcount.count_words("one   two\t\t three"), 3)

    def test_leading_and_trailing_separators_are_ignored(self) -> None:
        self.assertEqual(wordcount.count_words("\n\n  one two  \r\n"), 2)

    def test_each_ascii_separator_splits_words(self) -> None:
        for sep in (" ", "\t", "\n", "\r", "\x0b", "\x0c"):
            with self.subTest(separator=repr(sep)):
                self.assertEqual(wordcount.count_words(f"a{sep}b"), 2)

    def test_nbsp_is_part_of_a_word(self) -> None:
        self.assertEqual(wordcount.count_words("a\u00a0b"), 1)

    def test_unicode_line_separator_is_part_of_a_word(self) -> None:
        self.assertEqual(wordcount.count_words("c\u2028d"), 1)

    def test_file_separator_and_nel_are_part_of_a_word(self) -> None:
        self.assertEqual(wordcount.count_words("e\x1cf\x85g"), 1)

    def test_non_ascii_letters_form_words(self) -> None:
        self.assertEqual(wordcount.count_words("café naïve ☕"), 3)


class MainInProcessTests(unittest.TestCase):
    def test_empty_input_writes_zero(self) -> None:
        code, out, err = run_in_process(b"")
        self.assertEqual(code, 0)
        self.assertEqual(out, b"0\n")
        self.assertEqual(err, b"")

    def test_exactly_one_word(self) -> None:
        code, out, _ = run_in_process(b"x")
        self.assertEqual((code, out), (0, b"1\n"))

    def test_many_words_across_lines(self) -> None:
        code, out, _ = run_in_process(b"one two\nthree  four\n\nfive\n")
        self.assertEqual((code, out), (0, b"5\n"))

    def test_output_is_decimal_with_single_lf(self) -> None:
        text = b"w " * 1234
        code, out, _ = run_in_process(text)
        self.assertEqual(code, 0)
        self.assertEqual(out, b"1234\n")

    def test_argument_is_rejected_with_usage_code(self) -> None:
        code, out, err = run_in_process(b"x", ["extra"])
        self.assertEqual(code, wordcount.EXIT_USAGE)
        self.assertEqual(out, b"")
        self.assertNotEqual(err, b"")

    def test_invalid_utf8_is_rejected_with_decode_code(self) -> None:
        code, out, err = run_in_process(b"ok \xff\xfe")
        self.assertEqual(code, wordcount.EXIT_DECODE)
        self.assertEqual(out, b"")
        self.assertNotEqual(err, b"")

    def test_truncated_utf8_sequence_is_rejected(self) -> None:
        code, out, _ = run_in_process(b"abc \xe2\x82")
        self.assertEqual((code, out), (wordcount.EXIT_DECODE, b""))


class CommandLineTests(unittest.TestCase):
    def test_entry_point_counts_standard_input(self) -> None:
        result = run_cli(b"alpha beta")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"2\n")
        self.assertEqual(result.stderr, b"")

    def test_entry_point_counts_empty_input_as_zero(self) -> None:
        result = run_cli(b"")
        self.assertEqual((result.returncode, result.stdout), (0, b"0\n"))

    def test_entry_point_counts_whitespace_only_as_zero(self) -> None:
        result = run_cli(b" \t\n\n  \r\n\x0b\x0c")
        self.assertEqual((result.returncode, result.stdout), (0, b"0\n"))

    def test_entry_point_counts_nbsp_and_line_separator_inside_words(self) -> None:
        result = run_cli("a\u00a0b c\u2028d e\x1cf\x85g\n".encode("utf-8"))
        self.assertEqual((result.returncode, result.stdout), (0, b"3\n"))

    def test_entry_point_rejects_argument_with_code_two(self) -> None:
        result = run_cli(b"x", ["extra"])
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")

    def test_entry_point_rejects_invalid_utf8_with_code_three(self) -> None:
        result = run_cli(b"ok \xff\xfe")
        self.assertEqual(result.returncode, 3)
        self.assertEqual(result.stdout, b"")
        self.assertNotIn(b"Traceback", result.stderr)


class ArchitectureTests(unittest.TestCase):
    def test_entry_point_exists_at_application_root(self) -> None:
        self.assertTrue(ENTRY.is_file())

    def test_entry_point_imports_only_standard_library(self) -> None:
        tree = ast.parse(ENTRY.read_text(encoding="utf-8"))
        modules: list[str] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules.extend(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                modules.append(node.module.split(".")[0])
        allowed = set(sys.stdlib_module_names)
        self.assertTrue(all(name in allowed for name in modules), modules)

    def test_entry_point_does_not_reference_sources_directory(self) -> None:
        self.assertNotIn("sources", ENTRY.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
