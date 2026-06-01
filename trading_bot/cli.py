import os
import argparse
from bot.logging_config import logger
from bot.validators import validate_inputs
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager

def main():
    parser = argparse.ArgumentParser(
        description="Simplistic Binance Futures (USDT-M) Testnet Desk Automation Bot."
    )
    parser.add_argument("--symbol", required=True, help="Trading Pair Asset Identifier (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Market Execution Position Vector")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP_MARKET"], help="Order execution type logic")
    parser.add_argument("--quantity", type=float, required=True, help="Order volume size parameter")
    parser.add_argument("--price", type=float, help="Target limit matching point (Required if order type is LIMIT)")
    parser.add_argument("--stop-price", type=float, help="Trigger benchmark activation point (Required if order type is STOP_MARKET)")

    args = parser.parse_args()

    # Environmental secret access extraction checks
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        logger.error("Missing local environment secrets configuration setup matrix.")
        print("\n[!] Execution Aborted: Set local context environment parameters before launching execution loop:")
        print("    export BINANCE_TESTNET_API_KEY='your_key_here'")
        print("    export BINANCE_TESTNET_API_SECRET='your_secret_here'\n")
        return

    # Part 1: Input Validation
    clean_params = validate_inputs(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
        stop_price=args.stop_price
    )

    # Part 2: Core Engine Instantiations
    client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
    manager = OrderManager(client)

    print("\n" + "="*50)
    print("                ORDER REQUEST SUMMARY            ")
    print("="*50)
    print(f" Asset Token Pair : {clean_params['symbol']}")
    print(f" Execution Vector : {clean_params['side']}")
    print(f" Order Type Logic : {clean_params['type']}")
    print(f" Volume/Quantity  : {clean_params['quantity']}")
    if clean_params['price']:
        print(f" Limit Target     : {clean_params['price']}")
    if clean_params['stop_price']:
        print(f" Stop Trigger Pt  : {clean_params['stop_price']}")
    print("="*50 + "\n")

    # Part 3: Order dispatch
    result = manager.execute_order(clean_params)

    # Part 4: Handle Response Contexts
    print("\n" + "="*50)
    print("               EXECUTION SYSTEM RESPONSE         ")
    print("="*50)
    if result.get("success"):
        data = result["data"]
        print(" STATUS   : SUCCESS")
        print(f" Order ID : {data.get('orderId')}")
        print(f" State    : {data.get('status')}")
        print(f" Fill Qty : {data.get('executedQty')}")
        print(f" Avg Price: {data.get('avgPrice', 'N/A')} USDT")
        logger.info(f"Order successfully filled/placed. OrderId: {data.get('orderId')}")
    else:
        print(" STATUS   : FAILED")
        print(f" Reason   : {result.get('error', 'API Reject Information Payload Package Received.')}")
        if "data" in result:
            print(f" Payload Message: {result['data'].get('msg')} (Code: {result['data'].get('code')})")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()