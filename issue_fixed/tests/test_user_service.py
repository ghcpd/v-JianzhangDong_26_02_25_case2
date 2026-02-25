import pytest
from app.user_service import get_user_by_username

def test_get_existing_user():
    user = get_user_by_username("alice")
    assert user is not None
    assert user[1] == "alice"

def test_get_nonexistent_user():
    user = get_user_by_username("does_not_exist")
    assert user is None
