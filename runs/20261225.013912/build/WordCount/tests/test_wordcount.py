import subprocess
import sys
import unittest


class WordCountCliTests(unittest.TestCase):
    def run_cli(self, data: bytes, *args: str) -> subprocess.CompletedProcess[bytes]:
        return subprocess.run(
            [sys.executable, "wordcount.py", *args],
            input=data,
            capture_output=True,
            check=False,
        )

    def test_empty_input_prints_zero(self):
        result = self.run_cli(b"")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, b"0\n", b""))

    def test_whitespace_only_input_prints_zero(self):
        result = self.run_cli(b" \t\n\r\v\f")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, b"0\n", b""))

    def test_ascii_separators_split_maximal_runs(self):
        result = self.run_cli(b"one two\nthree  four\n\nfive\r\tsix\vseven\feight")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, b"8\n", b""))

    def test_adjacent_non_ascii_separators_stay_inside_words(self):
        result = self.run_cli("a\u00a0b c\u2028d e\u001cf\u0085g".encode())
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, b"3\n", b""))

    def test_single_word_without_trailing_newline(self):
        result = self.run_cli(b"word")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, b"1\n", b""))

    def test_unicode_whitespace_other_than_ascii_remains_in_words(self):
        result = self.run_cli("café naïve\n☕".encode())
        self.assertEqual((result.returncode, result.stdout), (0, b"2\n"))

    def test_invalid_utf8_returns_decode_error_status(self):
        result = self.run_cli(b"ok \xff")
        self.assertEqual((result.returncode, result.stdout), (3, b""))

    def test_arguments_return_usage_error_status(self):
        result = self.run_cli(b"ignored", "extra")
        self.assertEqual((result.returncode, result.stdout), (2, b""))


if __name__ == "__main__":
    unittest.main()
