Binance Futures Testnet Trading Bot

A command-line Python application for placing Market and Limit orders on the Binance Futures Testnet (USDT-M). The project is built with a modular structure, input validation, logging, and exception handling.



Installation:>>>>

Clone the repository:

git clone https://github.com/Aswanth-97/Trading_bot.git
cd Trading_bot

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
Order ID     : 19522103544
Side         : BUY
Type         : LIMIT
Status       : NEW
Quantity     : 0.0020
Executed Qty : 0.0000
Price        : 30000.00
========================================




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