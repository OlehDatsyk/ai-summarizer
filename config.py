"""
config.py
Centralized configuration management for the AI Summarizer application.

Loads and validates environment variables using python-dotenv.
Following the Single Responsibility Principle, this module's only
job is to expose validated configuration values to the rest of the app.
No other module should call os.getenv() directly.
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load variables from a local .env file (if present) into the process
# environment. This must run before Config.load() is called.
load_dotenv()

logger = logging.getLogger(__name__)


class ConfigError(Exception):
    """Raised when required configuration is missing or invalid."""


@dataclass(frozen=True)
class Config:
    """Immutable application configuration, loaded once at startup."""

    openai_api_key: str
    openai_model: str
    default_temperature: float
    max_input_characters: int
    flask_secret_key: str
    flask_debug: bool
    host: str
    port: int

    @staticmethod
    def load() -> "Config":
        """
        Build a validated Config instance from environment variables.

        Raises:
            ConfigError: if a required variable is missing or malformed.
        """
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise ConfigError(
                "OPENAI_API_KEY is not set. Copy '.env.example' to '.env' and set "
                "OPENAI_API_KEY=sk-... with your real OpenAI API key."
            )

        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()
        if not model:
            raise ConfigError("OPENAI_MODEL cannot be empty.")

        try:
            default_temperature = float(os.getenv("DEFAULT_TEMPERATURE", "0.4"))
        except ValueError as exc:
            raise ConfigError("DEFAULT_TEMPERATURE must be a float, e.g. 0.4") from exc

        if not 0.0 <= default_temperature <= 2.0:
            raise ConfigError("DEFAULT_TEMPERATURE must be between 0.0 and 2.0")

        try:
            max_input_characters = int(os.getenv("MAX_INPUT_CHARACTERS", "20000"))
        except ValueError as exc:
            raise ConfigError("MAX_INPUT_CHARACTERS must be an integer") from exc

        if max_input_characters <= 0:
            raise ConfigError("MAX_INPUT_CHARACTERS must be a positive integer")

        flask_secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-me")
        flask_debug = os.getenv("FLASK_DEBUG", "true").strip().lower() in {"1", "true", "yes"}
        host = os.getenv("FLASK_HOST", "127.0.0.1").strip()

        try:
            port = int(os.getenv("FLASK_PORT", "5000"))
        except ValueError as exc:
            raise ConfigError("FLASK_PORT must be an integer") from exc

        return Config(
            openai_api_key=api_key,
            openai_model=model,
            default_temperature=default_temperature,
            max_input_characters=max_input_characters,
            flask_secret_key=flask_secret_key,
            flask_debug=flask_debug,
            host=host,
            port=port,
        )


def configure_logging() -> None:
    """Configure application-wide logging (call once, at startup)."""
    log_level = os.getenv("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
