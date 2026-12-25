#!/bin/sh
# WordCount test runner (POSIX sh).
# Runs the unittest suite under tests/ with python3 from the application root.
set -eu

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
PROJECT_DIR=$(cd "$SCRIPT_DIR/.." && pwd)
cd "$PROJECT_DIR"

exec python3 -m unittest discover -s tests -t . -v
