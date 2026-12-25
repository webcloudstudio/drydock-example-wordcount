# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 5744
- execution id: -

## Stories built
- Count whitespace-delimited words from standard input. (word-count) [story]

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 720)
- implements: FEATURE-WordCount.md (SP 1949)
- context: ARCHITECTURE.md (SP 1479)

## Pre-build acceptance observation
- GREEN (prepassed): efa26976-f217-5536-95da-83bc9acc752b (FEATURE-WordCount.md)
  intent: Runs separated by each of the six ASCII separators are counted as separate words, and the count is written with one trailing LF.
  return code: 0
  stdout:
    b'7\n' b''
- GREEN (prepassed): 172bed22-e11b-5d03-bb51-89c1b6cfb73c (FEATURE-WordCount.md)
  intent: A nonbreaking space does not separate words, so the two words joined by it are counted as one.
  return code: 0
  stdout:
    b'2\n' b''
- GREEN (prepassed): 0a42b522-f331-5c60-8068-ca8e8496a1f3 (FEATURE-WordCount.md)
  intent: Empty standard input yields a count of zero.
  return code: 0
  stdout:
    b'0\n' b''
- GREEN (prepassed): 08c08d57-a3a0-57d9-b720-536c7f8d0aab (FEATURE-WordCount.md)
  intent: Input made only of the six separators yields a count of zero.
  return code: 0
  stdout:
    b'0\n' b''
- GREEN (prepassed): 70aeac05-2a87-5cba-bab6-bdf894b7fc89 (FEATURE-WordCount.md)
  intent: Valid multibyte UTF-8 text is counted by character runs, so accented words and a symbol each count as one word.
  return code: 0
  stdout:
    b'3\n' b''
- GREEN (prepassed): b63c7352-b6c5-54db-82bb-13f00c164886 (FEATURE-WordCount.md)
  intent: A trailing newline does not change the word count.
  return code: 0
  stdout:
    b'2\n' b''
    b'2\n' b''
- GREEN (prepassed): 15383b83-1039-5b7a-a8c9-d8d722acdaba (FEATURE-WordCount.md)
  intent: The program reads standard input and opens no file, so it contains no call to open a named file.
  return code: 0
  stdout:
    []

## Post-build programmatic acceptance
- PASS: efa26976-f217-5536-95da-83bc9acc752b (FEATURE-WordCount.md)
  intent: Runs separated by each of the six ASCII separators are counted as separate words, and the count is written with one trailing LF.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    b'7\n' b''
- PASS: 172bed22-e11b-5d03-bb51-89c1b6cfb73c (FEATURE-WordCount.md)
  intent: A nonbreaking space does not separate words, so the two words joined by it are counted as one.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    b'2\n' b''
- PASS: 0a42b522-f331-5c60-8068-ca8e8496a1f3 (FEATURE-WordCount.md)
  intent: Empty standard input yields a count of zero.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    b'0\n' b''
- PASS: 08c08d57-a3a0-57d9-b720-536c7f8d0aab (FEATURE-WordCount.md)
  intent: Input made only of the six separators yields a count of zero.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    b'0\n' b''
- PASS: 70aeac05-2a87-5cba-bab6-bdf894b7fc89 (FEATURE-WordCount.md)
  intent: Valid multibyte UTF-8 text is counted by character runs, so accented words and a symbol each count as one word.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    b'3\n' b''
- PASS: b63c7352-b6c5-54db-82bb-13f00c164886 (FEATURE-WordCount.md)
  intent: A trailing newline does not change the word count.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    b'2\n' b''
    b'2\n' b''
- PASS: 15383b83-1039-5b7a-a8c9-d8d722acdaba (FEATURE-WordCount.md)
  intent: The program reads standard input and opens no file, so it contains no call to open a named file.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount/runs/20261225.004228/build/.drydock-candidates/38d996e9-9d26-4f52-89c9-09f73ffa13ad/0c1bb3d7-e5cc-462c-b1b8-f66fff578b69/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    []

## Build summary
(no summary returned)
