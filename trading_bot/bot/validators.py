import sys
from bot.logging_config import logger

VALID_SIDES = {"BUY", "SELL"}
VALID_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"} 

def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    errors = []

    if not symbol or not symbol.isalnum():
        errors.append(f"Invalid symbol format: '{symbol}'. Expected uppercase alphanumeric (e.g., BTCUSDT).")

    if side.upper() not in VALID_SIDES:
        errors.append(f"Invalid side: '{side}'. Must be one of {VALID_SIDES}")

    if order_type.upper() not in VALID_TYPES:
        errors.append(f"Invalid order type: '{order_type}'. Must be one of {VALID_TYPES}")

    if quantity <= 0:
        errors.append(f"Quantity must be greater than zero. Received: {quantity}")

    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        errors.append("Price parameter is mandatory and must be greater than zero for LIMIT orders.")

    if order_type.upper() == "STOP_MARKET" and (stop_price is None or stop_price <= 0):
        errors.append("Stop price parameter is mandatory and must be greater than zero for STOP_MARKET orders.")

    if errors:
        for err in errors:
            logger.error(f"Validation Failure: {err}")
        sys.exit(1)

    return {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
        "price": price,
        "stop_price": stop_price
    }
