@echo off
title SecOps CyberDefense Platform (Port 8007)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting SecOps CyberDefense Platform at http://127.0.0.1:8007 ...
start "" http://127.0.0.1:8007
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8007 --reload
pause
