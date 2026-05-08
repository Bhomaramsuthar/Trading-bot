# Binance Futures Testnet Trading Bot

A fully structured, Python-based trading bot that interfaces with the Binance Futures Testnet (USDT-M). This project features a robust command-line interface (CLI), a web-based UI, comprehensive input validation, and centralized logging.

## Project Structure
```text
Trading-Bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # API authentication and connection
│   ├── logging_config.py  # Centralized logging setup
│   ├── orders.py          # Core order placement logic
│   └── validators.py      # Input validation logic
├──.env.example            # Replace with .env
├──.gitignore
├── app.py                 # Streamlit Web UI
├── trading_bot.log        # Log file of the interactions
├── cli.py                 # Typer Command-Line Interface
├── README.md
└── requirements.txt
```
## Features
- <b>Clean Architecture:</b><br> Strict separation between presentation (CLI/Web), business logic (Orders), and configuration.

- <b>Dual Interfaces:</b><br> Execute trades via a fast CLI (Typer) or a graphical web dashboard (Streamlit).

- <b>Three Order Types:</b><br> Supports MARKET, LIMIT, and STOP_MARKET orders.

- <b>Strict Validation:</b><br> Pre-flight checks ensure prices, quantities, and order types are valid before hitting the API.

- <b>Robust Logging:</b><br> All API requests, payloads, and responses are continuously written to trading_bot.log.

## Setup Instructions
<b>1. Install Dependencies:</b>
Ensure you have Python 3.x installed, then run:
```Bash
pip install -r requirements.txt
```
<b>2. Configure Environment Variables:</b>
You need valid Binance Futures Testnet API credentials to connect.

Rename a file named .env.example to .env (in the root directory).

Add your keys to the file like this:

```Plaintext
BINANCE_TESTNET_API_KEY=your_actual_api_key_here
BINANCE_TESTNET_SECRET_KEY=your_actual_secret_key_here
```
Replace your_actual_api_key_here and your_actual_secret_key_here with your generated testnet keys.

<b>3. How to Run: Command Line Interface (CLI)</b>
- You can view the interactive help menu at any time by running:
```Bash
python cli.py --help
```
- Place a MARKET Order:
```Bash
python cli.py BTCUSDT BUY MARKET 0.01
```
- Place a LIMIT Order:
(Requires the --price flag)
```Bash
python cli.py ETHUSDT SELL LIMIT 0.5 --price 3500.00
```
- Place a STOP_MARKET Order:
(Requires the --stop-price flag)

```Bash
python cli.py SOLUSDT BUY STOP_MARKET 1.5 --stop-price 145.00
```
<b>4.  How to Run: Web Dashboard (Streamlit)</b>
- To launch the graphical user interface, run the following command in your terminal:

```Bash
streamlit run app.py
```
This will automatically open a local web server in your default browser where you can place and validate orders visually.