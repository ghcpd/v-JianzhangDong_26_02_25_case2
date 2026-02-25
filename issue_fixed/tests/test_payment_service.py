import pytest
from app.payment_service import process_payment

def test_basic_payment():
    result = process_payment(100, "4111111111111111")
    assert result is True

def test_large_payment():
    result = process_payment(999999, "4111111111111111")
    assert result is True
