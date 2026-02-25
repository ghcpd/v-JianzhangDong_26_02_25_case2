import pytest
from app import config
from app.user_service import get_user_by_username

def test_secret_not_hardcoded():
    assert config.API_KEY != "my_super_secret_api_key_12345"

def test_sql_injection_prevention():
    malicious_input = "alice' OR '1'='1"
    user = get_user_by_username(malicious_input)
    assert user is None
