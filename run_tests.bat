@echo off
where python >nul 2>&1 || (
  echo Python not found
  exit /b 1
)
python -m pytest -q || python test_simple.py
