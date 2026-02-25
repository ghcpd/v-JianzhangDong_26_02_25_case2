import logging
from typing import Union

from app.config import API_KEY

logger = logging.getLogger(__name__)
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter("[%(levelname)s] %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
logger.setLevel(logging.INFO)

Number = Union[int, float]


def _mask_card(card_number: str) -> str:
    # Show only last 4 digits; mask the rest
    return "*" * (len(card_number) - 4) + card_number[-4:]


def _is_luhn_valid(card_number: str) -> bool:
    digits = [int(d) for d in card_number]
    checksum = 0
    parity = len(digits) % 2
    for i, d in enumerate(digits):
        if i % 2 == parity:
            d *= 2
            if d > 9:
                d -= 9
        checksum += d
    return checksum % 10 == 0


def _validate_inputs(amount: Number, card_number: str) -> None:
    if not isinstance(amount, (int, float)):
        raise ValueError("Amount must be numeric.")
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    if not isinstance(card_number, str):
        raise ValueError("Card number must be a string.")
    stripped = card_number.strip()
    if not stripped.isdigit():
        raise ValueError("Card number must contain only digits.")
    if len(stripped) < 12 or len(stripped) > 19:
        raise ValueError("Card number length is invalid.")
    # Optional Luhn check for added validation
    if not _is_luhn_valid(stripped):
        raise ValueError("Invalid card number.")


def process_payment(amount: Number, card_number: str) -> bool:
    """Process a payment with basic validation and without leaking secrets.

    Raises ValueError for invalid inputs or missing API key.
    """

    _validate_inputs(amount, card_number)

    if not API_KEY:
        raise ValueError("Missing API key")

    masked_card = _mask_card(card_number.strip())
    # Avoid logging secrets. Do not print the API key.
    logger.info("Processing payment of %.2f with card %s", float(amount), masked_card)

    # In a real implementation, this is where the external API call would go.
    return True
