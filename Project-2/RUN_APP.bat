@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Project is not set up yet. Run SETUP.bat first.
    pause
    exit /b 1
)
if not exist ".env" (
    echo .env file is missing. Run SETUP.bat first, then add your Gemini API key.
    pause
    exit /b 1
)
".venv\Scripts\python.exe" -m streamlit run app.py
pause
