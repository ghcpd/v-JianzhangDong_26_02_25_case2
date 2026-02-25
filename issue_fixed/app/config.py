"""Configuration module.

Secrets must be provided via environment variables.
A non-sensitive default is used for local/test environments but should be overridden in production.
"""

import os
from typing import Optional


DEFAULT_API_KEY = "test_api_key"
DEFAULT_DB_PASSWORD = "not_used_in_tests"


def _get_env(name: str, default: Optional[str] = None, allow_empty: bool = False) -> str:
    """
    Fetch an environment variable with optional default.
    Raises a ValueError if empty values are not allowed and the resolved value is falsy.
    """

    value = os.environ.get(name, default)
    if not allow_empty and (value is None or str(value).strip() == ""):
        raise ValueError(f"Environment variable '{name}' is required but not set.")
    return value


# Public settings
API_KEY: str = _get_env("APP_API_KEY", DEFAULT_API_KEY)
DB_PASSWORD: str = _get_env("DB_PASSWORD", DEFAULT_DB_PASSWORD, allow_empty=True)

# Optional: centralize DB file location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.environ.get("APP_DB_FILE", os.path.join(BASE_DIR, "users.db"))
