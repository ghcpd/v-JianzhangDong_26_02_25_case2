from app.config import API_KEY


def _validate_amount(amount) -> None:
    if not isinstance(amount, (int, float)):
        raise ValueError("Amount must be a number")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")


def _validate_card_number(card_number: str) -> None:
    if not isinstance(card_number, str):
        raise ValueError("Card number must be a string")
    digits_only = card_number.replace(" ", "")
    if not digits_only.isdigit() or not (13 <= len(digits_only) <= 19):
        raise ValueError("Invalid card number")


def process_payment(amount, card_number):
    """Process a payment after validating inputs.

    Raises ValueError on invalid input.
    """
    if not API_KEY:
        raise ValueError("Missing API key")

    _validate_amount(amount)
    _validate_card_number(card_number)

    # Real integrations would call payment provider here.
    print(f"Processing payment of {amount} with card {card_number}")
    return True
