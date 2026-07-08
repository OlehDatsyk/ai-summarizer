"""
app.py
Flask application entry point for the AI Summarizer.

Responsibilities (Single Responsibility Principle):
- Wire up HTTP routes.
- Validate incoming requests.
- Delegate actual summarization work to `summarizer.Summarizer`.
- Translate domain errors into clean JSON HTTP responses.

Run directly with:  python app.py
Or via Flask CLI:    flask --app app run
"""

from __future__ import annotations

import logging
from typing import Tuple

from flask import Flask, Response, jsonify, render_template, request
from werkzeug.exceptions import HTTPException

from config import Config, ConfigError, configure_logging
from summarizer import (
    Summarizer,
    SummarizerError,
    SummaryMode,
    count_words,
    estimate_reading_time_minutes,
)

configure_logging()
logger = logging.getLogger(__name__)


def create_app() -> Flask:
    """
    Application factory.

    Using a factory function (rather than module-level globals) keeps the
    app testable and avoids import-time side effects leaking into other
    modules -- a small but meaningful SOLID/clean-code practice.
    """
    app = Flask(__name__)

    try:
        config = Config.load()
    except ConfigError as exc:
        logger.error("Configuration error: %s", exc)
        raise SystemExit(f"Configuration error: {exc}") from exc

    app.secret_key = config.flask_secret_key
    app.config["APP_CONFIG"] = config

    summarizer_service = Summarizer(api_key=config.openai_api_key, model=config.openai_model)

    @app.get("/")
    def index() -> str:
        """Render the single-page application shell."""
        return render_template("index.html")

    @app.get("/api/health")
    def health() -> Tuple[Response, int]:
        """Simple health check endpoint, useful for uptime monitoring."""
        return jsonify({"status": "ok", "model": config.openai_model}), 200

    @app.post("/api/summarize")
    def summarize() -> Tuple[Response, int]:
        """
        Summarize submitted text.

        Expected JSON body:
            {
                "text": str,          # required, the text to summarize
                "mode": str,          # optional: concise|detailed|bullets|all
                "temperature": float  # optional: 0.0 - 2.0
            }

        Returns JSON:
            {
                "concise_summary": str,
                "detailed_summary": str,
                "bullet_summary": [str, ...],
                "key_takeaways": [str, ...],
                "mode": str,
                "word_count": int,
                "estimated_reading_time_minutes": float
            }
        """
        payload = request.get_json(silent=True)
        if payload is None:
            return jsonify({"error": "Request body must be valid JSON."}), 400

        text = str(payload.get("text", "")).strip()
        mode_raw = str(payload.get("mode", SummaryMode.ALL.value)).strip().lower()
        temperature_raw = payload.get("temperature", config.default_temperature)

        if not text:
            return jsonify({"error": "Field 'text' is required and cannot be empty."}), 400

        if len(text) > config.max_input_characters:
            return (
                jsonify(
                    {
                        "error": (
                            "Input text exceeds the maximum allowed length of "
                            f"{config.max_input_characters} characters."
                        )
                    }
                ),
                400,
            )

        try:
            mode = SummaryMode(mode_raw)
        except ValueError:
            valid_modes = ", ".join(m.value for m in SummaryMode)
            return (
                jsonify({"error": f"Invalid mode '{mode_raw}'. Must be one of: {valid_modes}"}),
                400,
            )

        try:
            temperature = float(temperature_raw)
        except (TypeError, ValueError):
            return jsonify({"error": "Field 'temperature' must be a number."}), 400

        if not 0.0 <= temperature <= 2.0:
            return jsonify({"error": "Field 'temperature' must be between 0.0 and 2.0."}), 400

        try:
            result = summarizer_service.summarize(text=text, mode=mode, temperature=temperature)
        except SummarizerError as exc:
            logger.warning("Summarization failed: %s", exc)
            return jsonify({"error": str(exc)}), 502
        except Exception:  # noqa: BLE001 - final safety net, never leak stack traces
            logger.exception("Unhandled exception during summarization")
            return jsonify({"error": "An unexpected server error occurred."}), 500

        response_body = {
            **result.to_dict(),
            "mode": mode.value,
            "word_count": count_words(text),
            "estimated_reading_time_minutes": estimate_reading_time_minutes(text),
        }
        return jsonify(response_body), 200

    @app.errorhandler(HTTPException)
    def handle_http_exception(exc: HTTPException) -> Tuple[Response, int]:
        """Ensure all HTTP errors (404, 405, etc.) return JSON, not HTML."""
        return jsonify({"error": exc.description}), exc.code or 500

    return app


app = create_app()

if __name__ == "__main__":
    cfg: Config = app.config["APP_CONFIG"]
    logger.info("Starting AI Summarizer on http://%s:%d (debug=%s)", cfg.host, cfg.port, cfg.flask_debug)
    app.run(host=cfg.host, port=cfg.port, debug=cfg.flask_debug)
