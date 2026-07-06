Binance Futures Testnet Trading Bot

A command-line Python application for placing Market and Limit orders on the Binance Futures Testnet (USDT-M). The project is built with a modular structure, input validation, logging, and exception handling.

Project Structure---->
trading_bot/
│
├── bot/
│   ├── client.py              # Binance API wrapper
│   ├── orders.py              # Order placement logic
│   ├── validators.py          # Input validation
│   └── logging_config.py      # Logging configuration
│
├── logs/
│   └── trading_bot.log
│
├── cli.py                     # CLI entry point
├── config.py                  # Environment configuration
├── .env                       # API credentials (not committed)
├── requirements.txt
├── .gitignore
└── README.md



Installation

Clone the repository:

git clone <your-repository-url>
cd trading_bot

Create a virtual environment:

python -m venv .venv

Activate it:

Linux / macOS
source .venv/bin/activate
Windows
.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
Environment Variables

Create a .env file in the project root.

API_KEY=YOUR_TESTNET_API_KEY
SECRET_KEY=YOUR_TESTNET_SECRET_KEY
BASE_URL=https://testnet.binancefuture.com

Important: Use Binance Futures Testnet API keys, not production Binance API keys.

=========Usage===========
Market Order>>>>

python cli.py   --symbol BTCUSDT   --side BUY   --type LIMIT   --quantity 0.001


Limit Order>>>>>>

python cli.py   --symbol BTCUSDT   --side BUY   --type LIMIT   --quantity 0.002 --price 3000



==========Example Output==============>>

Order Placed Successfully
========================================
Symbol       : BTCUSDT
Order ID     : 19514026347
Status       : NEW
Side         : BUY
Type         : MARKET
Quantity     : 0.001
Executed Qty : 0.000





==========Logging============>>

Application logs are stored in:

logs/trading_bot.log

The log file records:

Order requests
Order responses
Binance API errors
Unexpected exceptions
Error Handling

The application handles:

Invalid user input
Missing parameters
Binance API errors
Network failures
Unexpected runtime errors