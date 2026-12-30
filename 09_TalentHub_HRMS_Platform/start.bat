@echo off
title TalentHub HRMS Platform (Port 8009)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting TalentHub HRMS Platform at http://127.0.0.1:8009 ...
start "" http://127.0.0.1:8009
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8009 --reload
pause
