# Binance Futures Testnet Trading Bot
A simplified Python trading bot for Binance USDT-M Futures Testnet that supports MARKET and LIMIT order placement using a clean CLI interface.

# Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Binance Futures Testnet integration
- CLI based interface using argparse
- Enhanced CLI output using Rich
- Structured and reusable codebase
- Logging support for API requests/responses
- Exception handling
- Input validation

# Project Structure

trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore

# Setup Instructions

## 1. Clone the Repository
git clone <your-repository-url>
cd trading_bot

## 2. Install Dependency 
pip install -r requirements.txt

## 3. Configure API Keys
Create a .env file in the project root directory:

BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret

## 4. Binance Futures Testnet
Base URL used: https://testnet.binancefuture.com

## 5. Run Examples
# 5.1 MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# 5.2 LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000

# 5.3 Sample Output
Connecting to Binance Futures Testnet...

Placing Order...

Order Placed Successfully!

Example order details:

Order ID     : 13168355476
Symbol       : BTCUSDT
Side         : SELL
Order Type   : LIMIT
Status       : NEW
Executed Qty : 0.0000
Price        : 120000.00

## 6. Logging
Logs are stored in:
logs/trading.log

The application logs:

- Order requests
- API responses
- Errors and exceptions

## 7. Validation Implemented
- BUY / SELL validation
- MARKET / LIMIT validation
- Quantity validation
- LIMIT order price validation
- Error Handling

## 8. The application handles:
- Invalid user input
- Binance API errors
- Network failures
- Missing API credentials
- Unexpected exceptions
- Assumptions
- Binance USDT-M Futures Testnet only
- LIMIT orders use GTC (Good Till Cancelled)
- Python 3.10+ recommended

## 9. Bonus Feature Implemented
# Enhanced CLI UX using:
- Rich tables
- Colored terminal output
- Structured response display

## 10. Requirements
- python-binance
- python-dotenv
- rich


## Author
Sambhav Raj
