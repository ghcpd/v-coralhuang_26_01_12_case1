#!/bin/bash
# Test runner for fake-useragent Issue #287 fix
# Unix/Linux/macOS shell script

echo "============================================================"
echo "Fake User-Agent - Issue #287 Fix - Test Runner"
echo "============================================================"
echo ""

echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "ERROR: Python is not installed or not in PATH"
        echo "Please install Python 3.6 or higher"
        exit 1
    fi
    PYTHON_CMD="python"
else
    PYTHON_CMD="python3"
fi

$PYTHON_CMD --version
echo ""

echo "============================================================"
echo "Running tests..."
echo "============================================================"
echo ""

$PYTHON_CMD test_simple.py

if [ $? -eq 0 ]; then
    echo ""
    echo "============================================================"
    echo "ALL TESTS PASSED"
    echo "============================================================"
    exit 0
else
    echo ""
    echo "============================================================"
    echo "TESTS FAILED"
    echo "============================================================"
    exit 1
fi
