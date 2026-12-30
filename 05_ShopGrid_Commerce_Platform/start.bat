@echo off
title ShopGrid Commerce Platform (Port 8005)
cd /d "%~dp0"
set "PYTHONPATH=%CD%"
set "PYTHON_EXE=%CD%\..\.venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
echo Starting ShopGrid Commerce Platform at http://127.0.0.1:8005 ...
start "" http://127.0.0.1:8005
"%PYTHON_EXE%" -m uvicorn app.main:app --host 127.0.0.1 --port 8005 --reload
pause
