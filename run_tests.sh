#!/usr/bin/env bash
set -euo pipefail

echo
printf "Running tests for Issue #287...\n\n"
python3 test_simple.py
printf "\nAll tests completed!\n\n"