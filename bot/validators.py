VALID_SIDES = ["BUY", "SELL"]
VALID_TYPES = ["MARKET", "LIMIT"]


def validate_order(symbol, side, order_type, quantity, price):
    if not symbol:
        raise ValueError("Symbol cannot be empty.")

    if side not in VALID_SIDES:
        raise ValueError("Invalid side. Use BUY or SELL.")

    if order_type not in VALID_TYPES:
        raise ValueError("Invalid order type.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        if price <= 0:
            raise ValueError("Price must be greater than zero.")