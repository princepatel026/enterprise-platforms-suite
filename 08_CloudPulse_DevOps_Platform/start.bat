@echo off
title CloudPulse DevOps Platform (Port 8008)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting CloudPulse DevOps Platform at http://127.0.0.1:8008 ...
start "" http://127.0.0.1:8008
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8008 --reload
pause
