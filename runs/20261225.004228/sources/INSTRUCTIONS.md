# WordCount

Implement a single Python 3.11 standard-library program, `wordcount.py`, at the application root.
A user pipes text to `python3 wordcount.py` to count its words.

- Reject any command-line argument with exit code 2 and empty standard output.
- Read standard input as strict UTF-8. Reject invalid input with exit code 3 and empty standard output.
- Count maximal nonempty runs of characters separated by ASCII space, tab, LF, CR, vertical tab
  or form feed. Only those six characters separate words. A nonbreaking space belongs to a word.
- Write the decimal count followed by one LF and exit 0. Standard error is empty on success.
  Send any diagnostics to standard error.

Empty input and separator-only input both yield 0. The text `café naïve ☕` yields 3.
A final newline does not change the count.
