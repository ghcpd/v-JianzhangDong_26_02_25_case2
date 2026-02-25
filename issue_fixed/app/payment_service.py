from app.config import API_KEY


def _validate_card_number(card):
    if not isinstance(card, str):
        return False
    if not card.isdigit():
        return False
    length = len(card)
    return 13 <= length <= 19


def process_payment(amount, card_number):
    # ensure API key is present
    if not API_KEY:
        raise ValueError("Missing API key")

    # validate amount
    if not isinstance(amount, (int, float)):
        raise ValueError("Amount must be numeric")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    # validate card number
    if not _validate_card_number(card_number):
        raise ValueError("Invalid card number")

    # in a real system we'd call out to a payment gateway here
    print(f"Processing payment of {amount} with card {card_number} using API_KEY={API_KEY}")
    return True
