#!/usr/bin/env bash
set -euo pipefail
python -m pip install -r requirements.txt --quiet
python test_simple.py
if [ $? -eq 0 ]; then
  echo "Tests passed."
else
  echo "Tests failed with code $?"
  exit 1
fi
