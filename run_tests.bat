@echo off
REM Test runner for fake-useragent Issue #287 fix
REM Windows batch script

echo ============================================================
echo Fake User-Agent - Issue #287 Fix - Test Runner
echo ============================================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.6 or higher
    pause
    exit /b 1
)
echo.

echo ============================================================
echo Running tests...
echo ============================================================
echo.

python test_simple.py

if errorlevel 1 (
    echo.
    echo ============================================================
    echo TESTS FAILED
    echo ============================================================
    pause
    exit /b 1
) else (
    echo.
    echo ============================================================
    echo ALL TESTS PASSED
    echo ============================================================
    pause
    exit /b 0
)
