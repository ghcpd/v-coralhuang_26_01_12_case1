@echo off
python -m pip install -r requirements.txt
python test_simple.py
if %ERRORLEVEL% EQU 0 (
  echo Tests passed.
) else (
  echo Tests failed with errorlevel %ERRORLEVEL%.
  exit /b %ERRORLEVEL%
)