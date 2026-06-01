import hmac
import hashlib
import time
import requests
from urllib.parse import urlencode
from bot.logging_config import logger

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str):
        if not api_key or not api_secret:
            logger.critical("API credentials missing. Execution halted.")
            raise ValueError("API Key and Secret must be configured.")
        
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = "https://testnet.binancefuture.com"

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

    def send_signed_request(self, method: str, endpoint: str, payload: dict) -> dict:
        url = f"{self.base_url}{endpoint}"
        
        payload["timestamp"] = int(time.time() * 1000)
        payload["recvWindow"] = 6000 # 6-second tolerance 
        
        query_string = urlencode(payload)
        signature = self._generate_signature(query_string)
        full_query = f"{query_string}&signature={signature}"

        headers = {
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        }

        logger.debug(f"Sending {method} request to {endpoint} with payload: {payload}")

        try:
            if method.upper() == "POST":
                response = requests.post(url, data=full_query, headers=headers, timeout=10)
            elif method.upper() == "GET":
                response = requests.get(f"{url}?{full_query}", headers=headers, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method context: {method}")

            logger.debug(f"Raw Response Code: {response.status_code}")
            logger.debug(f"Raw Response Body: {response.text}")

            res_json = response.json()
            
            if response.status_code != 200:
                logger.error(f"Binance API rejected execution. Error Code: {res_json.get('code')} | Msg: {res_json.get('msg')}")
                return {"success": False, "data": res_json}

            return {"success": True, "data": res_json}

        except requests.exceptions.Timeout:
            logger.error("Network timeout while attempting connection to Binance Testnet.")
            return {"success": False, "error": "Network timeout occurred."}
        except requests.exceptions.RequestException as net_err:
            logger.error(f"Underlying transport connection failure: {net_err}")
            return {"success": False, "error": str(net_err)}
        except Exception as generic_err:
            logger.error(f"Unexpected operational failure: {generic_err}")
            return {"success": False, "error": str(generic_err)}