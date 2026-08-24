# AI Summarizer - Complete Beginner's Instruction Guide

This guide assumes you have **never used Python, Git, Visual Studio Code, a terminal, virtual environments, or an API before.** Every step is spelled out. Follow it top to bottom the first time; after that, you'll only need the "Running the App" section (or just double-click the startup script - see that section).

---

## Table of Contents

1. [What this app does](#1-what-this-app-does)
2. [Installing Python](#2-installing-python)
3. [Installing Git (optional but recommended)](#3-installing-git-optional-but-recommended)
4. [Installing Visual Studio Code](#4-installing-visual-studio-code)
5. [Required VS Code Extensions](#5-required-vs-code-extensions)
6. [Opening the Project](#6-opening-the-project)
7. [Creating a Virtual Environment](#7-creating-a-virtual-environment)
8. [Activating the Virtual Environment](#8-activating-the-virtual-environment)
9. [Installing Dependencies](#9-installing-dependencies)
10. [Creating the .env File](#10-creating-the-env-file)
11. [Getting Your OpenAI API Key](#11-getting-your-openai-api-key)
12. [Running the Application](#12-running-the-application)
13. [Using the Easy Startup Scripts](#13-using-the-easy-startup-scripts)
14. [Testing the Application](#14-testing-the-application)
15. [Using Every Feature](#15-using-every-feature)
16. [Troubleshooting](#16-troubleshooting)
17. [FAQ](#17-faq)
18. [Common Mistakes](#18-common-mistakes)
19. [Security Recommendations](#19-security-recommendations)
20. [Next Learning Steps](#20-next-learning-steps)

---

## 1. What This App Does

AI Summarizer is a small website that runs on your own computer. You paste in a block of text (an article, an essay, meeting notes, anything), click a button, and it uses an AI model to give you back:

- A short summary
- A longer, detailed summary
- Bullet points
- Key takeaways

It's built with **Python** (a programming language) using a framework called **Flask** (a tool for building websites with Python), plus a simple HTML/CSS/JavaScript front end.

You do not need to know how to code to run this app. You just need to follow the setup steps once.

---

## 2. Installing Python

Python is the programming language this app is written in. Your computer does not come with the right version by default, so you need to install it.

### Windows

1. Go to **https://www.python.org/downloads/** in your web browser.
2. Click the big yellow **"Download Python 3.x.x"** button (any version 3.10 or newer is fine).
3. Open the downloaded file to start the installer.
4. **Very important:** On the first installer screen, check the box that says **"Add python.exe to PATH"** (older versions say "Add Python to PATH"). If you skip this, your computer won't be able to find Python later.
5. Click **Install Now** and wait for it to finish.
6. Close the installer.

### macOS

1. Go to **https://www.python.org/downloads/** in your web browser.
2. Click the button to download the macOS installer (a `.pkg` file).
3. Open the downloaded file and follow the on-screen installer steps (Continue -> Continue -> Agree -> Install).
4. Enter your Mac password if prompted.

### Verifying the install

Open a terminal (see [Section 6](#6-opening-the-project) for how) and type:

**Windows:**
```bash
python --version
```

**macOS:**
```bash
python3 --version
```

You should see something like `Python 3.12.4`. If you instead see an error like "command not found" or "not recognized," see [Troubleshooting](#16-troubleshooting).

---

## 3. Installing Git (Optional but Recommended)

Git is a tool for tracking changes to code and uploading it to sites like GitHub. You don't strictly need it just to *run* this app, but it's good practice to have it, especially if you plan to publish this project.

### Windows

1. Go to **https://git-scm.com/download/win**
2. The download should start automatically. Open the installer.
3. Click "Next" through the default options (the defaults are fine for beginners).
4. Click **Install**, then **Finish**.

### macOS

1. Open **Terminal** (see Section 6 below).
2. Type `git --version` and press Enter.
3. If Git isn't installed, macOS will prompt you to install the "Command Line Developer Tools." Click **Install** and wait for it to finish.

### Verifying the install

In a terminal, type:
```bash
git --version
```
You should see something like `git version 2.44.0`.

---

## 4. Installing Visual Studio Code

Visual Studio Code (VS Code) is a free code editor - think of it as a more powerful version of Notepad, built specifically for writing and running code.

1. Go to **https://code.visualstudio.com/**
2. Click the **Download** button for your operating system (Windows or Mac).
3. Open the downloaded installer and follow the prompts (defaults are fine).
4. Launch Visual Studio Code once installation finishes.

---

## 5. Required VS Code Extensions

Extensions add extra features to VS Code. You need one:

1. Open VS Code.
2. Click the **Extensions** icon in the left-hand sidebar (it looks like four small squares, or press `Ctrl+Shift+X` on Windows / `Cmd+Shift+X` on Mac).
3. Type **"Python"** in the search box.
4. Find the extension called **"Python"** published by **Microsoft** (it usually has the most installs and a blue checkmark).
5. Click **Install**.

That's the only required extension. It gives VS Code the ability to understand Python code, run it, and manage virtual environments for you.

*(Optional, but nice to have: search for "Pylance" too - it's usually installed automatically alongside the Python extension and gives you better autocomplete.)*

---

## 6. Opening the Project

1. Unzip the project folder (`ai-summarizer`) somewhere easy to find, like your Desktop or Documents folder.
2. Open **Visual Studio Code**.
3. Go to the top menu: **File -> Open Folder...** (on Mac: **File -> Open...**).
4. Navigate to and select the `ai-summarizer` folder (the one containing `app.py`, `requirements.txt`, etc.) - select the *folder itself*, not an individual file inside it.
5. Click **Select Folder** (Windows) or **Open** (Mac).
6. VS Code will reload with a file list on the left showing all the project's files. This is called the **Explorer** panel.

### Opening a terminal inside VS Code

A terminal is a text-based way to type commands directly to your computer, instead of clicking icons. You'll use it for the next several steps.

1. In VS Code's top menu, click **Terminal -> New Terminal**.
2. A panel opens at the bottom of the window with a blinking cursor. This terminal is automatically "pointed at" your project folder - meaning any command you type runs inside `ai-summarizer`.

You'll keep this terminal open for the rest of the setup.

---

## 7. Creating a Virtual Environment

A **virtual environment** is an isolated, self-contained copy of Python just for this project. It keeps this project's dependencies from mixing with (or breaking) any other Python projects on your computer. Think of it as a clean, private toolbox just for this app.

In the VS Code terminal, type the command for your operating system and press Enter:

**Windows:**
```bash
python -m venv venv
```

**macOS:**
```bash
python3 -m venv venv
```

This creates a new folder called `venv` inside your project. Nothing visible happens on screen besides the command finishing - that's normal. (This folder is already excluded from Git via `.gitignore`, so it won't be uploaded if you publish the project.)

---

## 8. Activating the Virtual Environment

"Activating" tells your terminal to use the isolated Python toolbox you just created instead of your computer's main Python installation.

**Windows (PowerShell - the default VS Code terminal):**
```bash
venv\Scripts\Activate.ps1
```

> If you see a red error mentioning "execution policies," PowerShell is blocking scripts for security reasons. Fix it by running this once:
> ```bash
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```
> Type `Y` and press Enter if asked to confirm, then try activating again.

**Windows (Command Prompt, if you're using `cmd.exe` instead of PowerShell):**
```bash
venv\Scripts\activate.bat
```

**macOS (Terminal / zsh / bash):**
```bash
source venv/bin/activate
```

**How do I know it worked?** Your terminal prompt will now show `(venv)` at the very start of the line, like:
```
(venv) C:\Users\you\ai-summarizer>
```

You need to do this activation step **every time** you open a new terminal to work on this project (the startup scripts in Section 13 do this for you automatically).

---

## 9. Installing Dependencies

"Dependencies" are other people's pre-written code packages that this project relies on (like Flask, the web framework). With your virtual environment activated (you should still see `(venv)` in your prompt), run:

```bash
pip install -r requirements.txt
```

`pip` is Python's package installer. This command reads the `requirements.txt` file and installs the exact package versions this project needs: `Flask`, `openai`, `python-dotenv`, and `Werkzeug`. You'll see a bunch of text scroll by as each package downloads - that's normal. It takes under a minute on most connections.

---

## 10. Creating the .env File

A `.env` file stores private configuration values - most importantly, your secret OpenAI API key - outside of your actual code, so you never accidentally publish secrets to GitHub.

1. In the VS Code Explorer panel on the left, find the file named `.env.example`.
2. Make a copy of it and rename the copy to exactly `.env` (no `.example` on the end). The easiest way is via the terminal:

   **Windows (PowerShell):**
   ```bash
   Copy-Item .env.example .env
   ```

   **macOS:**
   ```bash
   cp .env.example .env
   ```

3. Click on the new `.env` file in the Explorer panel to open it.
4. You'll see a line that looks like:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```
5. Replace `sk-your-api-key-here` with your real API key (see the next section for how to get one). Leave everything to the left of the `=` sign exactly as it is.
6. Save the file: `Ctrl+S` (Windows) or `Cmd+S` (Mac).

> ⚠️ Never share your `.env` file or paste its contents anywhere public. It contains your private key.

---

## 11. Getting Your OpenAI API Key

This app needs an API key from OpenAI to actually generate summaries - the app itself doesn't include AI, it calls OpenAI's service over the internet using your key, and OpenAI bills your account per use.

1. Go to **https://platform.openai.com/**
2. Sign up for an account, or log in if you already have one.
3. You may need to add a payment method under **Billing** - OpenAI's API is pay-as-you-go and isn't included with a free ChatGPT account.
4. Once logged in, go to **https://platform.openai.com/api-keys**
5. Click **Create new secret key**.
6. Give it a name (e.g., "ai-summarizer-local") and click **Create**.
7. **Copy the key immediately** - it starts with `sk-` and is only shown once. If you lose it, you'll need to create a new one.
8. Paste this key into your `.env` file as described in Section 10.

---

## 12. Running the Application

With your virtual environment activated (`(venv)` visible in your terminal prompt) and your `.env` file configured, run:

```bash
python app.py
```

You should see log output ending with something like:
```
Running on http://127.0.0.1:8000
```

Now open your web browser and go to:
```
http://127.0.0.1:8000
```

You should see the AI Summarizer page. To stop the server, click back into the VS Code terminal and press `Ctrl+C`.

> **Note:** As shipped, this project's `index.html`, `style.css`, and `script.js` files are in the main project folder rather than in `templates/` and `static/` subfolders, which Flask expects by default. If you run `python app.py` manually and get a `TemplateNotFound` error, create a `templates` folder and put `index.html` inside it, and a `static` folder with `style.css` and `script.js` inside it. See [PROJECT_REVIEW.md](./PROJECT_REVIEW.md) for full details. **The startup scripts described in the next section handle this for you automatically**, so if you're not comfortable doing this by hand, just use those instead.

---

## 13. Using the Easy Startup Scripts

To avoid typing terminal commands every time, this project includes two ready-to-use startup scripts. After you've done the one-time setup above (or even if you haven't - the scripts will do most of it for you), you can just double-click:

- **`Start App.bat`** - for Windows
- **`Start App (Mac).command`** - for macOS

### What the script does automatically

1. Checks that Python is installed.
2. Creates the virtual environment if it doesn't exist yet.
3. Activates it.
4. Installs any missing dependencies.
5. Checks for a `.env` file - if missing, creates one from `.env.example` and pauses so you can add your API key.
6. Makes sure the frontend files are where Flask expects them (`templates/` and `static/`).
7. Launches the app and tells you what URL to open in your browser.
8. If something goes wrong, it keeps the window open so you can read the error message instead of the window vanishing instantly.

### macOS: allowing the script to run

The first time you double-click `Start App (Mac).command`, macOS's security system (Gatekeeper) may block it since it wasn't downloaded from the App Store. If that happens:

1. Right-click (or Control-click) the file and choose **Open**.
2. Click **Open** again in the confirmation dialog.
3. It will run normally from then on.

If double-clicking does nothing at all, open Terminal, navigate to the project folder, and run:
```bash
chmod +x "Start App (Mac).command"
```
Then try double-clicking again.

---

## 14. Testing the Application

Once the app is running and you have the page open in your browser:

1. Check the health check endpoint works by visiting `http://127.0.0.1:8000/api/health` directly in your browser. You should see something like:
   ```json
   {"status": "ok", "model": "gpt-4o-mini"}
   ```
   If you see this, your server and configuration are working correctly.
2. Go back to `http://127.0.0.1:8000`, paste in a short paragraph of text, and click **Generate Summary**.
3. You should see results appear within a few seconds. If you get an error message on screen instead, check [Troubleshooting](#16-troubleshooting) below.

---

## 15. Using Every Feature

- **Source Text box** - paste any article, transcript, or block of text you want summarized.
- **Summary type dropdown:**
  - `All` - returns every field at once (concise summary, detailed summary, bullets, takeaways).
  - `Concise` - emphasizes a short, high-level summary.
  - `Detailed` - emphasizes a thorough, multi-paragraph summary.
  - `Bullet-point` - emphasizes short, scannable bullets.
- **Creativity (temperature) slider** - controls how "creative" vs. "precise" the AI's wording is. Lower = more consistent and literal; higher = more varied phrasing. For factual summaries, lower values are usually better.
- **Generate Summary button** - sends your text to the server for summarizing. You can also press `Ctrl+Enter` (`Cmd+Enter` on Mac) while your cursor is in the text box.
- **Result sections** - each summary type appears in its own labeled block, along with a word count and estimated reading time for your original text.
- **Copy buttons** - click **Copy** on any individual result block to copy just that section to your clipboard.
- **Dark Mode toggle** - switches the color theme; your choice is remembered on your device for next time.

---

## 16. Troubleshooting

**`'python' is not recognized as an internal or external command` (Windows)**
Python isn't on your system PATH. Reinstall Python and make sure to check "Add Python to PATH" during setup, or try using `py` instead of `python` (e.g., `py -m venv venv`).

**`python3: command not found` (macOS)**
Python wasn't installed correctly, or your terminal needs to be restarted. Close and reopen the terminal, or reinstall Python from python.org.

**PowerShell says running scripts is disabled**
Run this once in PowerShell:
```bash
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```
Then try activating the virtual environment again.

**`ModuleNotFoundError: No module named 'flask'` (or `openai`, `dotenv`)**
Your virtual environment isn't activated, or dependencies weren't installed. Check that your terminal prompt shows `(venv)`, then re-run `pip install -r requirements.txt`.

**`Configuration error: OPENAI_API_KEY is not set.`**
You haven't created a `.env` file, or it's missing a real key. Revisit Section 10. Double-check the file is named exactly `.env` - not `.env.txt` (Windows sometimes hides file extensions, so what looks like `.env` might actually be `.env.txt`; in File Explorer, enable "File name extensions" under the View tab to check).

**`jinja2.exceptions.TemplateNotFound: index.html`**
Flask can't find `index.html` because it isn't inside a `templates/` folder. See the note in Section 12, or just use the startup scripts from Section 13, which fix this automatically.

**The page loads but looks unstyled / broken**
This usually means `style.css` isn't being found either - same root cause as the `TemplateNotFound` issue above. Use the startup scripts, or manually place `style.css` and `script.js` inside a `static/` folder.

**`AuthenticationError` / `401` from OpenAI**
Your API key is invalid, expired, or has no remaining quota. Double check the key in `.env`, and confirm your billing/usage status at platform.openai.com/usage.

**`RateLimitError` / "Rate limit exceeded"**
You've hit OpenAI's request or spending limit. Wait a bit and try again, or check your usage tier on the OpenAI dashboard.

**Port 8000 already in use**
Something else on your computer is already using port 8000 (common on macOS, where AirPlay Receiver uses it). Either turn that off, or open `.env` and change `FLASK_PORT=8000` to something like `FLASK_PORT=5050`, then restart the app and visit `http://127.0.0.1:5050` instead.

**Changes to `.env` don't seem to take effect**
Environment variables are only read once, when the app starts. Stop the server (`Ctrl+C`) and restart it after saving `.env`.

---

## 17. FAQ

**Do I need to know how to code to use this?**
No. Setup requires typing a handful of terminal commands (all provided above) and editing one line in one text file (your API key). You don't need to understand the Python code itself to run the app.

**Is this free to use?**
The app itself is free and runs on your computer. However, it calls OpenAI's paid API, so each summary you generate costs a small amount of money from your OpenAI account (usually a fraction of a cent per request with `gpt-4o-mini`, depending on text length).

**Do I have to use VS Code?**
No - you can use any text editor and any terminal. VS Code is recommended because it has a built-in terminal and helpful Python tooling, which is easiest for beginners.

**Can I run this without the internet?**
No. The app needs an internet connection to reach OpenAI's servers to generate summaries.

**Can other people on my network access this app?**
By default, no - it only listens on `127.0.0.1` (your own computer). To share it more broadly, you'd need to change the `FLASK_HOST` setting and understand the security implications first (see Section 19).

**What does "temperature" mean?**
It's a setting that controls how random or predictable the AI's word choices are. `0` is very consistent and literal; higher values (up to `2.0`) produce more varied, less predictable phrasing.

---

## 18. Common Mistakes

- **Forgetting to activate the virtual environment** before installing packages or running the app - always check for `(venv)` in your prompt first.
- **Renaming `.env.example` incorrectly** - the file must be named exactly `.env`, with nothing after it.
- **Leaving the placeholder API key in `.env`** - `sk-your-api-key-here` is not a real key; you must replace it with your own.
- **Running `python app.py` from the wrong folder** - always run it from inside the `ai-summarizer` project folder, not a subfolder or a parent folder.
- **Committing `.env` to Git** - never do this; it contains your private API key. The `.gitignore` file already prevents this by default, but double-check before publishing.
- **Sharing your API key with anyone or pasting it into a public chat, forum, or screenshot.**
- **Expecting the app to work with no internet connection** - it needs to reach OpenAI's servers.

---

## 19. Security Recommendations

- Never commit your real `.env` file to Git or share it - it contains your private OpenAI key.
- Never paste your API key into chat messages, screenshots, forum posts, or any public space.
- If you ever suspect your key has leaked, immediately revoke it at platform.openai.com/api-keys and create a new one.
- Keep `FLASK_DEBUG=true` only while developing on your own machine. If you ever deploy this app somewhere reachable by other people, set `FLASK_DEBUG=false` and change `FLASK_SECRET_KEY` to a long random value.
- This app is designed to run locally on `127.0.0.1` (your own machine only). Don't expose it directly to the public internet without adding authentication, rate limiting, and a production-grade web server (e.g., `gunicorn` or `waitress`) - running Flask's built-in development server on the open internet is not safe.
- Set spending limits on your OpenAI account (under Billing -> Limits) so a bug or unexpected usage can't run up unexpected charges.

---

## 20. Next Learning Steps

If this project sparked your interest in learning more, here's a suggested path:

1. **Python basics** - variables, functions, loops, and data types (free resources: [python.org's official tutorial](https://docs.python.org/3/tutorial/), or freeCodeCamp's Python course).
2. **Flask basics** - how routes, templates, and requests work (start with Flask's official [Quickstart](https://flask.palletsprojects.com/en/latest/quickstart/)).
3. **Git & GitHub** - learn to track changes and publish projects publicly (try [GitHub's own Git Guide](https://github.com/git-guides)).
4. **Working with APIs** - understand how apps like this one talk to external services like OpenAI's.
5. **Environment variables & `.env` files** - why secrets are kept out of source code.
6. **Writing tests** - look into `pytest` to learn how to verify your code works correctly as you make changes.
7. **Deploying a Flask app** - once comfortable, learn how to safely put an app like this online (e.g., using a service like Render, Railway, or Fly.io, combined with a production server like `gunicorn`).

Good luck, and have fun experimenting with the app!
