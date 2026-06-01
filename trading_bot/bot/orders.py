from bot.client import BinanceFuturesClient
from bot.logging_config import logger

class OrderManager:
    def __init__(self, client: BinanceFuturesClient):
        self.client = client
        self.endpoint = "/fapi/v1/order"

    def execute_order(self, params: dict) -> dict:
        payload = {
            "symbol": params["symbol"],
            "side": params["side"],
            "type": params["type"],
            "quantity": params["quantity"]
        }

        if params["type"] == "LIMIT":
            payload["price"] = params["price"]
            payload["timeInForce"] = "GTC" 
            
        elif params["type"] == "STOP_MARKET":
            payload["stopPrice"] = params["stop_price"]

        logger.info(f"Routing {payload['type']} {payload['side']} payload for {payload['symbol']}...")
        return self.client.send_signed_request("POST", self.endpoint, payload)