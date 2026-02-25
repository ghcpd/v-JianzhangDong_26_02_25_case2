from app.config import API_KEY

def process_payment(amount, card_number):
    if not API_KEY:
        raise ValueError("Missing API key")
    print(f"Processing payment of {amount} with card {card_number} using API_KEY={API_KEY}")
    return True