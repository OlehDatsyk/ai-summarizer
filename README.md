# AI Summarizer

A production-ready text summarization web app built with **Python**, **Flask**, and the **OpenAI Responses API**. Paste any text and get a concise summary, a detailed summary, a bullet-point summary, and key takeaways — all in one request, with an estimated reading time, dark mode, and a responsive UI.

This README is written for **complete beginners** to Python/Flask projects and walks through every step of running this project **inside Visual Studio Code**, from an empty folder to a working app in your browser.

---

## Table of Contents

1. [What this project demonstrates](#what-this-project-demonstrates)
2. [Project structure](#project-structure)
3. [Prerequisites](#prerequisites)
4. [Step-by-step setup in Visual Studio Code](#step-by-step-setup-in-visual-studio-code)
5. [Running the app](#running-the-app)
6. [Using the app](#using-the-app)
7. [How the code is organized](#how-the-code-is-organized)
8. [API reference](#api-reference)
9. [Configuration reference (.env)](#configuration-reference-env)
10. [Troubleshooting / common errors](#troubleshooting--common-errors)
11. [Expected output example](#expected-output-example)
12. [Security notes](#security-notes)
13. [Next steps / ideas for extension](#next-steps--ideas-for-extension)

---

## What this project demonstrates

This project is intentionally written to showcase several important AI-engineering and software-engineering concepts:

| Concept | Where it lives |
|---|---|
| **OpenAI Responses API** | `summarizer.py` → `self._client.responses.create(...)` |
| **Structured Output (JSON Schema)** | `summarizer.py` → `_SUMMARY_JSON_SCHEMA` passed via `text={"format": {...}}` |
| **Prompt Engineering** | `summarizer.py` → `_SYSTEM_PROMPT`, `_build_user_prompt()`, `_MODE_INSTRUCTIONS` |
| **Temperature control** | `summarizer.py` → `temperature` parameter, exposed in the UI as a slider |
| **JSON response formatting** | `app.py` → every route returns `jsonify(...)` with a consistent schema |
| **Clean Code / SOLID** | Separate `config.py`, `summarizer.py`, `app.py` — each with one responsibility |
| **Type hints** | Every function signature across `config.py`, `summarizer.py`, `app.py` |
| **Exception handling** | Custom exceptions (`ConfigError`, `SummarizerError`) + specific `except` blocks per OpenAI error type |
| **Logging** | `logging` module configured in `config.py`, used everywhere instead of `print()` |

---

## Project structure

```
ai-summarizer/
├── app.py                 # Flask application: routes, request validation, error handling
├── summarizer.py          # OpenAI Responses API integration, prompt engineering, structured output
├── config.py               # Environment variable loading & validation, logging setup
├── templates/
│   └── index.html          # Single-page UI (Jinja2 template)
├── static/
│   ├── style.css            # Responsive, dark-mode-aware styling
│   └── script.js             # Frontend logic (fetch calls, rendering, copy-to-clipboard, theme toggle)
├── requirements.txt        # Python dependencies (pinned versions)
├── .env.example             # Template for required environment variables
├── .gitignore                # Files/folders excluded from version control
└── README.md                # This file
```

---

## Prerequisites

Before you start, make sure you have the following installed on your computer:

1. **Python 3.10 or newer**
   - Check by opening a terminal and running: `python --version` (or `python3 --version` on macOS/Linux)
   - If not installed, download it from [python.org/downloads](https://www.python.org/downloads/). **On Windows, check the box "Add Python to PATH" during installation.**

2. **Visual Studio Code (VS Code)**
   - Download from [code.visualstudio.com](https://code.visualstudio.com/)

3. **The VS Code Python extension**
   - Open VS Code → click the Extensions icon in the left sidebar (or press `Ctrl+Shift+X` / `Cmd+Shift+X`) → search for **"Python"** (by Microsoft) → click **Install**.

4. **An OpenAI API key**
   - Sign up / log in at [platform.openai.com](https://platform.openai.com/)
   - Go to **API Keys** and create a new secret key (it looks like `sk-...`)
   - Keep this safe — you'll paste it into a `.env` file in Step 5 below, and **nowhere else**.

5. **Git (optional)** — only needed if you plan to clone this from a repository or use version control. Not required if you simply download/copy the project folder.

---

## Step-by-step setup in Visual Studio Code

### Step 1 — Open the project folder in VS Code

1. Launch **Visual Studio Code**.
2. Go to **File → Open Folder...** (macOS: **File → Open...**).
3. Select the `ai-summarizer` folder (the one containing `app.py`, `requirements.txt`, etc.).
4. VS Code will open with the file explorer on the left showing all project files.

### Step 2 — Open a terminal inside VS Code

1. Go to **Terminal → New Terminal** in the top menu (or press `` Ctrl+` `` on Windows/Linux, `` Cmd+` `` on macOS).
2. A terminal panel opens at the bottom, already pointed at your project folder.

### Step 3 — Create a virtual environment

A virtual environment keeps this project's Python packages separate from the rest of your system. In the terminal, run:

**Windows (PowerShell or Command Prompt):**
```bash
python -m venv venv
```

**macOS / Linux:**
```bash
python3 -m venv venv
```

This creates a new folder called `venv/` inside your project (it's already excluded from Git via `.gitignore`).

### Step 4 — Activate the virtual environment

**Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```
> If PowerShell blocks the script with an "execution policy" error, run this once first:
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`, then try activating again.

**Windows (Command Prompt / cmd.exe):**
```bash
venv\Scripts\activate.bat
```

**macOS / Linux (bash/zsh):**
```bash
source venv/bin/activate
```

✅ When activated correctly, you'll see `(venv)` appear at the start of your terminal prompt.

> **Tip:** VS Code often detects the virtual environment automatically and offers to select it as the Python interpreter. If you see a notification in the bottom-right asking to select the interpreter, click it and choose the one inside `venv`. You can also do this manually: press `Ctrl+Shift+P` (`Cmd+Shift+P` on macOS), type "Python: Select Interpreter", and choose the `venv` entry.

### Step 5 — Install dependencies

With the virtual environment activated, run:

```bash
pip install -r requirements.txt
```

This installs Flask, the OpenAI SDK, python-dotenv, and Werkzeug at the exact versions this project was built and tested against.

### Step 6 — Create your `.env` file

1. In the VS Code file explorer, find `.env.example`.
2. Duplicate it and rename the copy to exactly `.env` (no `.example` suffix). You can do this in the terminal:

   **Windows (PowerShell):**
   ```bash
   Copy-Item .env.example .env
   ```

   **macOS / Linux:**
   ```bash
   cp .env.example .env
   ```

3. Open `.env` in VS Code and replace `sk-your-api-key-here` with your real OpenAI API key:

   ```
   OPENAI_API_KEY=sk-abc123...your-real-key...
   ```

4. Save the file (`Ctrl+S` / `Cmd+S`).

> ⚠️ **Never commit `.env` to Git or share it.** It contains your private API key. The `.gitignore` file already excludes it from version control.

---

## Running the app

With your virtual environment activated and `.env` configured, run:

```bash
python app.py
```

You should see log output similar to:

```
2026-07-08 10:15:02 | INFO     | app | Starting AI Summarizer on http://127.0.0.1:5000 (debug=True)
 * Running on http://127.0.0.1:5000
```

Now open your browser and go to:

```
http://127.0.0.1:5000
```

You should see the AI Summarizer interface. 🎉

To stop the server, click back into the VS Code terminal and press `Ctrl+C`.

---

## Using the app

1. **Paste text** into the "Source Text" box (an article, report, transcript, etc.).
2. Choose a **Summary type**:
   - **All** — returns concise, detailed, bullet-point summaries and key takeaways together.
   - **Concise** — emphasizes a short, high-level summary.
   - **Detailed** — emphasizes a thorough, multi-paragraph summary.
   - **Bullet-point** — emphasizes short, scannable bullets.
3. Adjust the **Creativity (temperature)** slider if desired:
   - Lower (closer to 0) → more precise, deterministic, conservative summaries.
   - Higher (closer to 1) → more varied phrasing, slightly more "creative" wording.
4. Click **Generate Summary** (or press `Ctrl+Enter` / `Cmd+Enter` while focused in the text box).
5. Review the results: concise summary, detailed summary, bullet points, key takeaways, word count, and estimated reading time.
6. Click **Copy** on any result block to copy just that section to your clipboard.
7. Toggle **Dark Mode** in the top-right corner — your preference is remembered on your device.

---

## How the code is organized

### `config.py`
Loads and validates all environment variables **once**, at startup, into an immutable `Config` object. No other file calls `os.getenv()` directly — this is the single source of truth for configuration. Also configures the `logging` module for the whole app.

### `summarizer.py`
The AI engineering core of the project:
- Defines a **JSON Schema** (`_SUMMARY_JSON_SCHEMA`) describing exactly what fields the model must return (`concise_summary`, `detailed_summary`, `bullet_summary`, `key_takeaways`).
- Builds a **system prompt** (persona + guardrails) and a **user prompt** (task instructions + delimited source text) — this is the prompt engineering layer.
- Calls `client.responses.create(...)` — the **OpenAI Responses API** — passing `temperature` and `text={"format": {"type": "json_schema", ...}}` to force **structured output**.
- Parses and validates the returned JSON into a typed `SummaryResult` dataclass.
- Exposes `estimate_reading_time_minutes()` and `count_words()` as small, pure, deterministic helper functions (computed locally rather than by the LLM, since they're simple arithmetic).

### `app.py`
The web layer:
- `create_app()` is an **application factory** that builds and configures the Flask app.
- `GET /` renders `templates/index.html`.
- `GET /api/health` is a simple health-check endpoint.
- `POST /api/summarize` validates the incoming JSON body, calls `Summarizer.summarize()`, and returns a consistent JSON response (or a JSON error with an appropriate HTTP status code).
- A global `HTTPException` handler ensures even 404/405 errors come back as JSON, not HTML, since this is an API-driven frontend.

### `templates/index.html`, `static/style.css`, `static/script.js`
A dependency-free frontend: semantic HTML, a CSS custom-property-based design system (light/dark themes), and vanilla JavaScript that calls `POST /api/summarize` via `fetch()` and renders the structured response.

---

## API reference

### `POST /api/summarize`

**Request body (JSON):**

```json
{
  "text": "Paste your source text here...",
  "mode": "all",
  "temperature": 0.4
}
```

| Field | Type | Required | Notes |
|---|---|---|---|
| `text` | string | ✅ yes | The text to summarize. Max length controlled by `MAX_INPUT_CHARACTERS`. |
| `mode` | string | optional | One of `concise`, `detailed`, `bullets`, `all`. Defaults to `all`. |
| `temperature` | number | optional | `0.0`–`2.0`. Defaults to `DEFAULT_TEMPERATURE` from `.env`. |

**Successful response (`200 OK`):**

```json
{
  "concise_summary": "A short 2-3 sentence summary...",
  "detailed_summary": "A longer, multi-paragraph summary...",
  "bullet_summary": [
    "First key point.",
    "Second key point."
  ],
  "key_takeaways": [
    "An actionable insight.",
    "Another memorable takeaway."
  ],
  "mode": "all",
  "word_count": 842,
  "estimated_reading_time_minutes": 4.2
}
```

**Error response (`4xx` / `5xx`):**

```json
{ "error": "Human-readable explanation of what went wrong." }
```

### `GET /api/health`

Returns `{"status": "ok", "model": "gpt-4o-mini"}` — useful for confirming the server is running and which model it's configured to use.

---

## Configuration reference (.env)

| Variable | Required | Default | Description |
|---|---|---|---|
| `OPENAI_API_KEY` | ✅ yes | — | Your secret OpenAI API key. |
| `OPENAI_MODEL` | no | `gpt-4o-mini` | Any OpenAI model that supports the Responses API + Structured Outputs. |
| `DEFAULT_TEMPERATURE` | no | `0.4` | Default sampling temperature (0.0–2.0) when the client doesn't specify one. |
| `MAX_INPUT_CHARACTERS` | no | `20000` | Maximum characters accepted in the `text` field. |
| `FLASK_SECRET_KEY` | no | `dev-secret-key-change-me` | Flask session secret. Change for any real deployment. |
| `FLASK_DEBUG` | no | `true` | Enables Flask's debug/auto-reload mode. Set to `false` in production. |
| `FLASK_HOST` | no | `127.0.0.1` | Host the dev server binds to. |
| `FLASK_PORT` | no | `5000` | Port the dev server listens on. |
| `LOG_LEVEL` | no | `INFO` | Logging verbosity: `DEBUG`, `INFO`, `WARNING`, or `ERROR`. |

---

## Troubleshooting / common errors

**`Configuration error: OPENAI_API_KEY is not set.`**
You haven't created a `.env` file, or it doesn't contain a valid `OPENAI_API_KEY`. Re-check Step 6 above. Make sure the file is named exactly `.env` (not `.env.txt` — some operating systems hide file extensions by default).

**`ModuleNotFoundError: No module named 'flask'` (or `openai`, `dotenv`)**
Your virtual environment isn't activated, or dependencies weren't installed. Run Step 4 (activate) then Step 5 (`pip install -r requirements.txt`) again. Check that your terminal prompt shows `(venv)`.

**`'python' is not recognized as an internal or external command` (Windows)**
Python isn't on your PATH. Reinstall Python from python.org and make sure to check "Add Python to PATH" during setup, or use `py` instead of `python` (e.g., `py -m venv venv`).

**PowerShell says running scripts is disabled**
Run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` in PowerShell once, then retry activating the virtual environment.

**The app starts but the page looks unstyled / broken**
Make sure you're running the app with `python app.py` from inside the `ai-summarizer` folder (not a subfolder), so Flask can find the `templates/` and `static/` directories using its default conventions.

**`AuthenticationError` / `401` from OpenAI**
Your API key is invalid, expired, or has no remaining quota. Double-check the key in `.env`, and verify billing/usage limits on [platform.openai.com](https://platform.openai.com/usage).

**`RateLimitError` / the app shows "Rate limit exceeded"**
You've hit OpenAI's request-rate or quota limit. Wait a bit and try again, or check your usage tier on the OpenAI dashboard.

**Port 5000 already in use**
Another process is using port 5000 (common on macOS, where AirPlay Receiver uses it). Either stop that process, or change `FLASK_PORT` in `.env` to something like `5050`, then restart the app.

**Changes to `.env` don't seem to take effect**
Environment variables are only read once, at startup (`config.py` runs `Config.load()` when the app starts). Stop the server (`Ctrl+C`) and run `python app.py` again after editing `.env`.

**I get a JSON parsing error / "malformed JSON" from the AI service**
This is rare thanks to Structured Outputs, but if it happens, simply try again — transient model issues can occasionally interrupt structured generation. The app already catches this via `SummarizerError` and returns a clean error message instead of crashing.

---

## Expected output example

**Input text (excerpt):**
> "Remote work adoption accelerated sharply after 2020, reshaping commercial real estate demand, urban commuting patterns, and how companies think about hiring across geographies. While some large employers have pushed for a return to the office, survey data consistently shows most knowledge workers prefer at least a hybrid arrangement..."

**Example response from `POST /api/summarize` (mode: `all`):**

```json
{
  "concise_summary": "Remote work adoption surged after 2020, permanently altering real estate demand, commuting habits, and hiring practices. Despite some employer pushback, most knowledge workers continue to prefer hybrid arrangements.",
  "detailed_summary": "The shift to remote work that accelerated during 2020 has had lasting effects across multiple domains. Commercial real estate demand has softened as companies reassess office space needs, while urban commuting patterns have shifted toward fewer, more flexible weekly trips. Hiring practices have also evolved, with many companies now recruiting talent across a wider range of geographies rather than requiring relocation. Although some large employers have publicly pushed for full office returns, survey data indicates that a majority of knowledge workers still favor hybrid schedules over either fully remote or fully in-office arrangements.",
  "bullet_summary": [
    "Remote work adoption accelerated sharply starting in 2020.",
    "Commercial real estate demand has been reshaped as a result.",
    "Urban commuting patterns have shifted toward more flexibility.",
    "Companies increasingly hire across broader geographies.",
    "Some large employers are pushing for a return to office.",
    "Survey data shows most knowledge workers prefer hybrid work."
  ],
  "key_takeaways": [
    "Hybrid work appears to be the durable middle ground most employees want.",
    "Real estate and commuting infrastructure are adapting to lower office attendance.",
    "Geographic hiring flexibility is now a competitive advantage for employers."
  ],
  "mode": "all",
  "word_count": 61,
  "estimated_reading_time_minutes": 0.3
}
```

The UI renders each of these fields into its own labeled section, with word count and reading time shown as stat cards at the top of the results panel.

---

## Security notes

- API keys are **only** read from environment variables via `config.py` — they are never hardcoded, logged, or sent to the frontend.
- `.env` is excluded from version control via `.gitignore`.
- All exceptions from the OpenAI SDK are caught and translated into safe, generic error messages — raw stack traces and internal details are never returned to the client.
- Input length is capped (`MAX_INPUT_CHARACTERS`) to reduce abuse and cost risk.
- For any real production deployment, set `FLASK_DEBUG=false`, use a proper WSGI server (e.g., `gunicorn` or `waitress`) instead of the Flask development server, set a strong random `FLASK_SECRET_KEY`, and put the app behind HTTPS.

---

## Next steps / ideas for extension

- Add streaming responses (Responses API supports streaming) for a "live typing" summary effect.
- Add file upload support (`.txt`, `.pdf`, `.docx`) that extracts text before summarizing.
- Add a summary history panel backed by a small database (SQLite).
- Add automated tests (`pytest`) for `summarizer.py` and `app.py` using mocked OpenAI responses.
- Add multi-language UI translation for the interface itself (the summarizer already handles non-English source text).

---

Built with Flask and the OpenAI Responses API.
