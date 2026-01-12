@echo off
python -m pytest -q
if %ERRORLEVEL% neq 0 exit /b %ERRORLEVEL%
echo.
echo All tests completed.
