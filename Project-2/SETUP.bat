@echo off
setlocal
cd /d "%~dp0"
echo ==========================================
echo       AI PDF Chatbot - First-time setup
echo ==========================================
where py >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=py -3"
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo Python was not found.
        echo Install Python 3.11 or 3.12 from https://www.python.org/downloads/
        echo During installation, enable "Add Python to PATH".
        pause
        exit /b 1
    )
    set "PYTHON=python"
)
if not exist ".venv\Scripts\python.exe" (
    echo Creating project virtual environment...
    %PYTHON% -m venv .venv
    if errorlevel 1 goto failed
)
echo Installing required packages...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
if not exist ".env" (
    copy ".env.example" ".env" >nul
    echo.
    echo Created .env file. Add your Google Gemini API key to it.
)
echo.
echo Setup complete.
echo Open .env, add GOOGLE_API_KEY, then double-click RUN_APP.bat.
pause
exit /b 0
:failed
echo.
echo Setup failed. Check the error above and try again.
pause
exit /b 1
