from typing import Optional


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> None:
    """
    Validate user input before sending an order to Binance.
    Raises ValueError if any input is invalid.
    """

    if not symbol.strip():
        raise ValueError("Symbol cannot be empty.")

    if side.upper() not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL.")

    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        if price <= 0:
            raise ValueError("Price must be greater than 0.")