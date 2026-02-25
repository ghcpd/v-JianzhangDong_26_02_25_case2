import os

# Secrets should come from environment variables, not hardcoded values
API_KEY = os.environ.get("API_KEY", "")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")

# Optionally provide a default for demonstration or testing purposes
# but avoid using real secrets in code
