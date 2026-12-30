@echo off
title LogiTrack SupplyChain Platform (Port 8006)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting LogiTrack SupplyChain Platform at http://127.0.0.1:8006 ...
start "" http://127.0.0.1:8006
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8006 --reload
pause
