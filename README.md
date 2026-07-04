# Binance Futures Testnet Trading Bot

A Python-based trading bot for Binance USDT-M Futures Testnet that supports Market and Limit orders through an interactive Streamlit web interface with structured logging, input validation, and error handling.

---

## Features

* Place **MARKET** and **LIMIT** orders
* Supports both **BUY** and **SELL** sides
* Interactive web interface using Streamlit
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
├── app.py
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

Create a Binance Futures Testnet account and generate API credentials from:

https://testnet.binancefuture.com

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

Create a `.env` file in the project root directory.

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

All orders are executed on the Binance Futures Testnet environment only.

No real funds are involved.

---

## Requirements

Dependencies used in this project:

```text
python-binance
python-dotenv
streamlit
```

Install them using:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

Streamlit will automatically start a local server and open the application in your default browser.

If it does not open automatically, you can access it using the local URL shown in the terminal output, typically:

```text
http://localhost:8501
```

---

## Using the Application

Fill in the following fields in the user interface:

* Trading Symbol
* Order Side (`BUY` or `SELL`)
* Order Type (`MARKET` or `LIMIT`)
* Quantity
* Price (required only for LIMIT orders)

Click the **Place Order** button to submit the order.

---

## Example MARKET Order

### Input

```text
Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.001
```

### Example Response

```text
Order ID: 123456789
Status: FILLED
Executed Quantity: 0.001
Average Price: 108450.25
```

---

## Example LIMIT Order

### Input

```text
Symbol: BTCUSDT
Side: SELL
Order Type: LIMIT
Quantity: 0.001
Price: 130000
```

### Example Response

```text
Order ID: 123456790
Status: NEW
Executed Quantity: 0
Average Price: 0
```

The order remains active until the market reaches the specified price or the order is cancelled.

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

Validation errors are displayed directly in the user interface.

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

* Invalid user input
* Missing required parameters
* Binance API exceptions
* Invalid symbols
* Invalid quantities
* Authentication errors
* Network connectivity issues

Errors are displayed in the Streamlit interface and recorded in the log file.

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

---
---