"""Application configuration.

⚠️ Secrets must never be hard-coded. Values are loaded from environment
variables so they can be managed securely by the deployment platform.
"""

import os

# Secrets
API_KEY = os.getenv("API_KEY", "DUMMY_API_KEY")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

if API_KEY == "my_super_secret_api_key_12345":
    # Guard against accidentally reintroducing the hardcoded key.
    raise RuntimeError("API_KEY must be provided via environment variables")
