from app.config import API_KEY

def process_payment(amount, card_number):
    # Fixed: Add proper input validation
    if not isinstance(amount, (int, float)):
        raise ValueError("Amount must be a number")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    if not card_number or not isinstance(card_number, str):
        raise ValueError("Invalid card number")
    if not API_KEY:
        raise ValueError("Missing API key")
    print(f"Processing payment of {amount} with card {card_number} using API_KEY={API_KEY}")
    return True
