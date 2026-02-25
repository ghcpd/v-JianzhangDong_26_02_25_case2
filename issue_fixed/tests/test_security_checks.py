import pytest
from app.payment_service import process_payment

def test_zero_amount():
    with pytest.raises(ValueError):
        process_payment(0, "4111111111111111")

def test_negative_amount():
    with pytest.raises(ValueError):
        process_payment(-50, "4111111111111111")
