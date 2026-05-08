def validate_order_input(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """Validates the inputs for business logic rules."""
    valid_sides = ["BUY", "SELL"]
    valid_types = ["MARKET", "LIMIT", "STOP_MARKET"]

    if side.upper() not in valid_sides:
        raise ValueError(f"Invalid side: '{side}'. Must be BUY or SELL.")
    
    if order_type.upper() not in valid_types:
        raise ValueError(f"Invalid order type: '{order_type}'. Must be MARKET, LIMIT, or STOP_MARKET.")
    
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    
    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        raise ValueError("A valid positive price must be provided for LIMIT orders.")

    if order_type.upper() == "STOP_MARKET" and (stop_price is None or stop_price <= 0):
        raise ValueError("A valid positive stop_price must be provided for STOP_MARKET orders.")
    
    return True