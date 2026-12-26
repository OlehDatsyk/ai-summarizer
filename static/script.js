/**
 * script.js
 * Frontend logic for the AI Summarizer single-page UI.
 *
 * Responsibilities:
 *  - Collect user input and call POST /api/summarize
 *  - Render the structured JSON response returned by the Flask backend
 *  - Handle dark mode (persisted in localStorage)
 *  - Handle copy-to-clipboard for each result block
 *  - Handle loading / error states
 *
 * No external frameworks - plain, dependency-free JavaScript.
 */

(() => {
  "use strict";

  // ---------- Element references ----------
  const sourceTextEl = document.getElementById("source-text");
  const charCountEl = document.getElementById("char-count");
  const modeSelectEl = document.getElementById("mode-select");
  const temperatureRangeEl = document.getElementById("temperature-range");
  const temperatureValueEl = document.getElementById("temperature-value");
  const summarizeBtn = document.getElementById("summarize-btn");
  const btnTextEl = document.getElementById("btn-text");
  const btnSpinnerEl = document.getElementById("btn-spinner");
  const errorMessageEl = document.getElementById("error-message");

  const emptyStateEl = document.getElementById("empty-state");
  const resultsEl = document.getElementById("results");

  const statWordCountEl = document.getElementById("stat-word-count");
  const statReadingTimeEl = document.getElementById("stat-reading-time");

  const conciseSummaryEl = document.getElementById("concise-summary");
  const detailedSummaryEl = document.getElementById("detailed-summary");
  const bulletSummaryEl = document.getElementById("bullet-summary");
  const keyTakeawaysEl = document.getElementById("key-takeaways");

  const themeToggleBtn = document.getElementById("theme-toggle");
  const themeIconEl = document.getElementById("theme-icon");
  const themeLabelEl = document.getElementById("theme-label");

  const THEME_STORAGE_KEY = "ai-summarizer-theme";

  // ---------- Dark mode ----------

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    const isDark = theme === "dark";
    themeIconEl.textContent = isDark ? "☀️" : "🌙";
    themeLabelEl.textContent = isDark ? "Light Mode" : "Dark Mode";
  }

  function initTheme() {
    const stored = localStorage.getItem(THEME_STORAGE_KEY);
    if (stored) {
      applyTheme(stored);
      return;
    }
    const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    applyTheme(prefersDark ? "dark" : "light");
  }

  themeToggleBtn.addEventListener("click", () => {
    const current = document.documentElement.getAttribute("data-theme");
    const next = current === "dark" ? "light" : "dark";
    applyTheme(next);
    localStorage.setItem(THEME_STORAGE_KEY, next);
  });

  initTheme();

  // ---------- Input helpers ----------

  function updateCharCount() {
    const length = sourceTextEl.value.length;
    charCountEl.textContent = `${length.toLocaleString()} character${length === 1 ? "" : "s"}`;
  }

  sourceTextEl.addEventListener("input", updateCharCount);
  updateCharCount();

  temperatureRangeEl.addEventListener("input", () => {
    temperatureValueEl.textContent = Number(temperatureRangeEl.value).toFixed(1);
  });

  // ---------- Error handling ----------

  function showError(message) {
    errorMessageEl.textContent = message;
    errorMessageEl.classList.remove("hidden");
  }

  function clearError() {
    errorMessageEl.textContent = "";
    errorMessageEl.classList.add("hidden");
  }

  // ---------- Loading state ----------

  function setLoading(isLoading) {
    summarizeBtn.disabled = isLoading;
    btnSpinnerEl.classList.toggle("hidden", !isLoading);
    btnTextEl.textContent = isLoading ? "Summarizing..." : "Generate Summary";
  }

  // ---------- Rendering ----------

  function renderList(listEl, items) {
    listEl.innerHTML = "";
    if (!items || items.length === 0) {
      const li = document.createElement("li");
      li.textContent = "No items returned.";
      listEl.appendChild(li);
      return;
    }
    for (const item of items) {
      const li = document.createElement("li");
      li.textContent = item;
      listEl.appendChild(li);
    }
  }

  function renderResults(data) {
    conciseSummaryEl.textContent = data.concise_summary || "";
    detailedSummaryEl.textContent = data.detailed_summary || "";
    renderList(bulletSummaryEl, data.bullet_summary);
    renderList(keyTakeawaysEl, data.key_takeaways);

    statWordCountEl.textContent = (data.word_count ?? 0).toLocaleString();
    statReadingTimeEl.textContent = `${data.estimated_reading_time_minutes ?? 0} min`;

    emptyStateEl.classList.add("hidden");
    resultsEl.classList.remove("hidden");
  }

  // ---------- API call ----------

  async function requestSummary() {
    clearError();

    const text = sourceTextEl.value.trim();
    if (!text) {
      showError("Please paste some text before generating a summary.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch("/api/summarize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          text,
          mode: modeSelectEl.value,
          temperature: Number(temperatureRangeEl.value),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        showError(data.error || "Something went wrong. Please try again.");
        return;
      }

      renderResults(data);
    } catch (err) {
      console.error("Network or parsing error:", err);
      showError("Could not reach the server. Check your connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  summarizeBtn.addEventListener("click", requestSummary);

  // Allow Ctrl/Cmd + Enter inside the textarea to trigger summarization.
  sourceTextEl.addEventListener("keydown", (event) => {
    const isSubmitCombo = (event.ctrlKey || event.metaKey) && event.key === "Enter";
    if (isSubmitCombo) {
      event.preventDefault();
      requestSummary();
    }
  });

  // ---------- Copy to clipboard ----------

  function collectTextFor(targetId) {
    const el = document.getElementById(targetId);
    if (!el) return "";

    if (el.tagName === "UL") {
      return Array.from(el.querySelectorAll("li"))
        .map((li) => `- ${li.textContent}`)
        .join("\n");
    }
    return el.textContent || "";
  }

  document.querySelectorAll(".copy-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const targetId = btn.getAttribute("data-target");
      const textToCopy = collectTextFor(targetId);

      if (!textToCopy.trim()) {
        return;
      }

      try {
        await navigator.clipboard.writeText(textToCopy);
        const originalLabel = btn.textContent;
        btn.textContent = "Copied!";
        btn.classList.add("copied");
        setTimeout(() => {
          btn.textContent = originalLabel;
          btn.classList.remove("copied");
        }, 1500);
      } catch (err) {
        console.error("Clipboard write failed:", err);
        showError("Could not copy to clipboard. Please copy manually.");
      }
    });
  });
})();
