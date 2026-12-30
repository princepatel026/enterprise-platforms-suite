@echo off
title NexusOS Enterprise Platform (Port 8000)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting NexusOS Enterprise Platform at http://127.0.0.1:8000 ...
start "" http://127.0.0.1:8000
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
pause
