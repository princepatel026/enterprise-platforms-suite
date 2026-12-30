@echo off
title FinLedger Banking Platform (Port 8004)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting FinLedger Banking Platform at http://127.0.0.1:8004 ...
start "" http://127.0.0.1:8004
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8004 --reload
pause
