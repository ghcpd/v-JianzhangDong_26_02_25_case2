import os

# Fixed: Use environment variables instead of hardcoded secrets
API_KEY = os.getenv("API_KEY", "test_api_key_default")
DB_PASSWORD = os.getenv("DB_PASSWORD", "test_db_password_default")
