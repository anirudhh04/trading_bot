
A structured, zero-dependency python-wrapper CLI automation tool constructed to safely route automated market operations directly into the Binance Futures Testnet environment (USDT-M structure layer).

## Architectural Foundations
- Cryptographic Independence: bypasses complex third-party library frameworks via manual low-level `HMAC-SHA256` query parameter signing methodologies using the standard `requests` networking engine layer.
- Fail-Safe Checking: Pre-check parsing engine verifies inputs completely before attempting interface links.
- Isolation Layers: Separate distinct files control processing validation logic loops, command execution wrappers, and output messaging structures cleanly.



```bash
pip install -r requirements.txt


Bash # for macOS/Linux
export BINANCE_TESTNET_API_KEY="your_binance_testnet_api_key"
export BINANCE_TESTNET_API_SECRET="your_binance_testnet_api_secret"

DOS # for windows 
set BINANCE_TESTNET_API_KEY=your_binance_testnet_api_key
set BINANCE_TESTNET_API_SECRET=your_binance_testnet_api_secret



Running Execution Profile

1. Market Order Dispatch
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

2. Limit Execution Operations Example
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.02 --price 68500

3. Stop-Market Order Placement
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.005 --stop-price 62000