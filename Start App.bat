@echo off
setlocal enabledelayedexpansion
title AI Summarizer - Startup
cd /d "%~dp0"

echo ====================================================================
echo   AI Summarizer - Windows Startup Script (Was made by Oleh Datsyk)
echo ====================================================================
echo.

REM ---------------------------------------------------------------
REM 1. Check that Python is installed and on PATH
REM ---------------------------------------------------------------
echo [1/7] Checking for Python...
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Python was not found on this computer.
    echo Please install Python 3.10 or newer from:
    echo     https://www.python.org/downloads/
    echo IMPORTANT: During installation, check the box that says
    echo            "Add Python to PATH".
    echo.
    echo After installing, close this window and double-click
    echo this script again.
    echo.
    pause
    exit /b 1
)
for /f "tokens=2" %%v in ('python --version 2^>^&1') do set PYVER=%%v
echo       Found Python %PYVER%
echo.

REM ---------------------------------------------------------------
REM 2. Create a virtual environment if one doesn't exist yet
REM ---------------------------------------------------------------
echo [2/7] Checking virtual environment...
if not exist "venv\Scripts\activate.bat" (
    echo       No virtual environment found. Creating one now...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Failed to create the virtual environment.
        echo.
        pause
        exit /b 1
    )
    echo       Virtual environment created successfully.
) else (
    echo       Virtual environment already exists. Skipping creation.
)
echo.

REM ---------------------------------------------------------------
REM 3. Activate the virtual environment
REM ---------------------------------------------------------------
echo [3/7] Activating virtual environment...
call "venv\Scripts\activate.bat"
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Failed to activate the virtual environment.
    echo Try deleting the "venv" folder and running this script again.
    echo.
    pause
    exit /b 1
)
echo       Virtual environment activated.
echo.

REM ---------------------------------------------------------------
REM 4. Install / verify dependencies
REM ---------------------------------------------------------------
echo [4/7] Checking dependencies...
pip show flask >nul 2>nul
if %errorlevel% neq 0 (
    echo       Installing dependencies from requirements.txt...
    echo       ^(this may take a minute the first time^)
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Failed to install dependencies.
        echo Check your internet connection and try again.
        echo.
        pause
        exit /b 1
    )
) else (
    echo       Dependencies already installed. Verifying versions...
    pip install -r requirements.txt --quiet
)
echo       Dependencies OK.
echo.

REM ---------------------------------------------------------------
REM 5. Verify the .env file exists (create it from the template
REM    if needed, then pause so the user can add their API key)
REM ---------------------------------------------------------------
echo [5/7] Checking .env configuration...
if not exist ".env" (
    if exist ".env.example" (
        echo       No .env file found. Creating one from .env.example...
        copy /y ".env.example" ".env" >nul
        echo.
        echo       ACTION REQUIRED:
        echo       1. Open the new ".env" file in Notepad or VS Code.
        echo       2. Replace "sk-your-api-key-here" with your real
        echo          OpenAI API key.
        echo       3. Save the file.
        echo       4. Double-click this script again to launch the app.
        echo.
        pause
        exit /b 0
    ) else (
        echo.
        echo ERROR: Neither .env nor .env.example was found.
        echo Cannot continue without configuration. Please restore
        echo the .env.example file from the project source.
        echo.
        pause
        exit /b 1
    )
) else (
    echo       .env file found.
)
echo.

REM ---------------------------------------------------------------
REM 6. Make sure Flask can find the frontend files. Flask expects
REM    templates in a "templates" folder and static assets (CSS/JS)
REM    in a "static" folder. Older copies of this project shipped
REM    index.html, style.css and script.js in the project root, so
REM    copy them into place if they aren't already there.
REM ---------------------------------------------------------------
echo [6/7] Verifying Flask folder structure...
if not exist "templates" mkdir templates
if not exist "static" mkdir static
if exist "index.html" if not exist "templates\index.html" (
    echo       Copying index.html into templates\...
    copy /y "index.html" "templates\index.html" >nul
)
if exist "style.css" if not exist "static\style.css" (
    echo       Copying style.css into static\...
    copy /y "style.css" "static\style.css" >nul
)
if exist "script.js" if not exist "static\script.js" (
    echo       Copying script.js into static\...
    copy /y "script.js" "static\script.js" >nul
)
echo       Folder structure OK.
echo.

REM ---------------------------------------------------------------
REM 7. Launch the application
REM ---------------------------------------------------------------
echo [7/7] Starting AI Summarizer...
echo.
echo       Once you see "Running on http://127.0.0.1:8000", open
echo       your browser and go to that address.
echo       Press CTRL+C in this window to stop the server.
echo.
python app.py

if %errorlevel% neq 0 (
    echo.
    echo ============================================
    echo   The application exited with an error.
    echo   Scroll up to read the error message above.
    echo   See INSTRUCTION.md for troubleshooting help.
    echo ============================================
    echo.
    pause
)

endlocal
