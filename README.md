# Binance Futures Testnet Trading Bot

A Python-based command line trading bot for Binance USDT-M Futures Testnet that supports Market and Limit orders with structured logging, input validation, and error handling.

---

## Features

* Place **MARKET** and **LIMIT** orders
* Supports both **BUY** and **SELL** sides
* Command line interface using `argparse`
* Input validation before API requests
* Structured project architecture
* API request and response logging
* Exception handling for:

  * Invalid input
  * Binance API errors
  * Network failures
  * Authentication failures

---

## Supported Order Types

| Order Type | Supported |
| ---------- | --------- |
| MARKET     | Yes       |
| LIMIT      | Yes       |

---

## Supported Order Sides

| Side | Supported |
| ---- | --------- |
| BUY  | Yes       |
| SELL | Yes       |

---

## Project Structure

```text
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
│   └── trading_bot.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Prerequisites

* Python 3.9 or newer
* Binance Futures Testnet account
* Binance Futures Testnet API credentials

Create a testnet account and generate API credentials from:

[Binance Futures Testnet](https://testnet.binancefuture.com)

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd trading_bot
```

### 2. Create a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

Example:

```env
BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here
```

---

## Configuration

The application uses the Binance Futures Testnet endpoint:

```text
https://testnet.binancefuture.com
```

All orders are placed on the testnet environment only.

No real funds are involved.

---

## Running the Application

General command format:

```bash
python cli.py --symbol SYMBOL --side SIDE --type ORDER_TYPE --quantity QUANTITY [--price PRICE]
```

---

## Examples

### MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Example output:

```text
========== ORDER REQUEST ==========
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001
===================================

========== ORDER RESPONSE ==========
Order ID     : 123456789
Status       : FILLED
Executed Qty : 0.001
Average Price: 108450.25
====================================

Order placed successfully.
```

---

### MARKET SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

### LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 100000
```

This order remains open until the market reaches the specified price.

---

### LIMIT SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 130000
```

---

## Validation Rules

The application validates all user input before sending requests to Binance.

Validation includes:

* Symbol must not be empty
* Side must be `BUY` or `SELL`
* Order type must be `MARKET` or `LIMIT`
* Quantity must be greater than zero
* LIMIT orders require a price
* Price must be greater than zero

Example invalid command:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001
```

Output:

```text
Validation Error: Price is required for LIMIT orders.
```

---

## Logging

The application stores logs in:

```text
logs/trading_bot.log
```

Logged events include:

* Order requests
* Order responses
* Validation failures
* API exceptions
* Network errors

Example log entry:

```text
2026-07-04 14:10:11 INFO Sending MARKET order:
{
    "symbol": "BTCUSDT",
    "side": "BUY",
    "quantity": 0.001
}

2026-07-04 14:10:12 INFO Response:
{
    "orderId": 123456789,
    "status": "FILLED",
    "executedQty": "0.001"
}
```

---

## Error Handling

The application handles:

* Invalid CLI input
* Missing required parameters
* Binance API exceptions
* Invalid symbols
* Invalid quantities
* Authentication errors
* Network connectivity issues

Errors are displayed to the user and recorded in the log file.

---

## Requirements

Dependencies are listed in `requirements.txt`.

Example:

```text
python-binance
python-dotenv
```

Install using:

```bash
pip install -r requirements.txt
```

---

## Deliverables Included

* Source code
* README.md
* requirements.txt
* Example MARKET order log
* Example LIMIT order log

---

## Assumptions

* Only Binance USDT-M Futures Testnet is supported.
* Spot trading is not supported.
* Quantity precision validation is delegated to Binance exchange rules.
* Symbol validation is delegated to Binance exchange rules.
* The application assumes valid API credentials are provided in the `.env` file.
* LIMIT orders use `GTC` (Good Till Cancelled) as the default `timeInForce` value.
* The application is intended for educational and evaluation purposes only.
