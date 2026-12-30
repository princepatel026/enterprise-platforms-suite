@echo off
title MediCore Hospital Platform (Port 8002)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting MediCore Hospital Platform at http://127.0.0.1:8002 ...
start "" http://127.0.0.1:8002
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8002 --reload
pause
