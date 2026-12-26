#!/bin/bash
# ---------------------------------------------------------------
# AI Summarizer - macOS Startup Script
# Double-click this file in Finder to set up and launch the app.
# ---------------------------------------------------------------

# Move into the folder this script lives in, no matter where it's
# double-clicked from.
cd "$(dirname "$0")" || exit 1

echo "=================================================================="
echo "  AI Summarizer - macOS Startup Script (Was made by Oleh Datsyk)"
echo "=================================================================="
echo ""

# ---------------------------------------------------------------
# 1. Check that Python 3 is installed
# ---------------------------------------------------------------
echo "[1/7] Checking for Python..."
if ! command -v python3 >/dev/null 2>&1; then
    echo ""
    echo "ERROR: Python 3 was not found on this Mac."
    echo "Please install it from https://www.python.org/downloads/"
    echo "or, if you have Homebrew installed, run: brew install python"
    echo ""
    echo "After installing, close this window and double-click"
    echo "this script again."
    echo ""
    read -p "Press Enter to close this window..."
    exit 1
fi
PYVER=$(python3 --version)
echo "      Found $PYVER"
echo ""

# ---------------------------------------------------------------
# 2. Create a virtual environment if one doesn't exist yet
# ---------------------------------------------------------------
echo "[2/7] Checking virtual environment..."
if [ ! -f "venv/bin/activate" ]; then
    echo "      No virtual environment found. Creating one now..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo ""
        echo "ERROR: Failed to create the virtual environment."
        echo ""
        read -p "Press Enter to close this window..."
        exit 1
    fi
    echo "      Virtual environment created successfully."
else
    echo "      Virtual environment already exists. Skipping creation."
fi
echo ""

# ---------------------------------------------------------------
# 3. Activate the virtual environment
# ---------------------------------------------------------------
echo "[3/7] Activating virtual environment..."
# shellcheck disable=SC1091
source "venv/bin/activate"
if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Failed to activate the virtual environment."
    echo "Try deleting the 'venv' folder and running this script again."
    echo ""
    read -p "Press Enter to close this window..."
    exit 1
fi
echo "      Virtual environment activated."
echo ""

# ---------------------------------------------------------------
# 4. Install / verify dependencies
# ---------------------------------------------------------------
echo "[4/7] Checking dependencies..."
if ! pip show flask >/dev/null 2>&1; then
    echo "      Installing dependencies from requirements.txt..."
    echo "      (this may take a minute the first time)"
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo ""
        echo "ERROR: Failed to install dependencies."
        echo "Check your internet connection and try again."
        echo ""
        read -p "Press Enter to close this window..."
        exit 1
    fi
else
    echo "      Dependencies already installed. Verifying versions..."
    pip install -r requirements.txt --quiet
fi
echo "      Dependencies OK."
echo ""

# ---------------------------------------------------------------
# 5. Verify the .env file exists (create it from the template
#    if needed, then pause so the user can add their API key)
# ---------------------------------------------------------------
echo "[5/7] Checking .env configuration..."
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        echo "      No .env file found. Creating one from .env.example..."
        cp ".env.example" ".env"
        echo ""
        echo "      ACTION REQUIRED:"
        echo "      1. Open the new '.env' file in TextEdit or VS Code."
        echo "      2. Replace 'sk-your-api-key-here' with your real"
        echo "         OpenAI API key."
        echo "      3. Save the file."
        echo "      4. Double-click this script again to launch the app."
        echo ""
        read -p "Press Enter to close this window..."
        exit 0
    else
        echo ""
        echo "ERROR: Neither .env nor .env.example was found."
        echo "Cannot continue without configuration. Please restore"
        echo "the .env.example file from the project source."
        echo ""
        read -p "Press Enter to close this window..."
        exit 1
    fi
else
    echo "      .env file found."
fi
echo ""

# ---------------------------------------------------------------
# 6. Make sure Flask can find the frontend files. Flask expects
#    templates in a "templates" folder and static assets (CSS/JS)
#    in a "static" folder. Older copies of this project shipped
#    index.html, style.css and script.js in the project root, so
#    copy them into place if they aren't already there.
# ---------------------------------------------------------------
echo "[6/7] Verifying Flask folder structure..."
mkdir -p templates
mkdir -p static
if [ -f "index.html" ] && [ ! -f "templates/index.html" ]; then
    echo "      Copying index.html into templates/..."
    cp "index.html" "templates/index.html"
fi
if [ -f "style.css" ] && [ ! -f "static/style.css" ]; then
    echo "      Copying style.css into static/..."
    cp "style.css" "static/style.css"
fi
if [ -f "script.js" ] && [ ! -f "static/script.js" ]; then
    echo "      Copying script.js into static/..."
    cp "script.js" "static/script.js"
fi
echo "      Folder structure OK."
echo ""

# ---------------------------------------------------------------
# 7. Launch the application
# ---------------------------------------------------------------
echo "[7/7] Starting AI Summarizer..."
echo ""
echo "      Once you see 'Running on http://127.0.0.1:8000', open"
echo "      your browser and go to that address."
echo "      Press CTRL+C in this window to stop the server."
echo ""
python3 app.py
STATUS=$?

if [ $STATUS -ne 0 ]; then
    echo ""
    echo "============================================"
    echo "  The application exited with an error."
    echo "  Scroll up to read the error message above."
    echo "  See INSTRUCTION.md for troubleshooting help."
    echo "============================================"
    echo ""
    read -p "Press Enter to close this window..."
fi
