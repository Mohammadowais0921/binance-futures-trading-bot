# Binance Futures Testnet Trading Bot

A command-line based trading bot developed in Python for the Binance Futures Testnet. The application allows users to place **Market** and **Limit** orders through a simple CLI while validating inputs, logging activities, and handling exceptions gracefully.

---

## Project Overview


The application connects to the Binance Futures Testnet using API credentials stored securely in environment variables. It supports placing Market and Limit orders, validates user input before sending requests, logs important events, and provides clear command-line feedback.

---

## Features

- Connects to Binance Futures Testnet
- Place **Market Orders**
- Place **Limit Orders**
- Supports **BUY** and **SELL**
- Command Line Interface (CLI) using `argparse`
- Input validation before placing orders
- Secure API key management using `.env`
- Logging of application events and API operations
- Exception handling for invalid inputs and API errors
- Modular and maintainable project structure

---

## Technologies Used

- Python 3.x
- python-binance
- python-dotenv
- argparse
- logging

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── cli.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validator.py
│
├── logs/
│   └── trading.log
│
├── .env
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
└── venv/
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd trading_bot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the project root.

```
API_KEY=YOUR_BINANCE_API_KEY
API_SECRET=YOUR_BINANCE_SECRET_KEY
```

---

## Usage

### Market BUY

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### Market SELL

```bash
python main.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

### Limit BUY

```bash
python main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

---

### Limit SELL

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 62000
```

---

## Input Validation

The application validates:

- Trading Symbol
- Order Side (BUY / SELL)
- Order Type (MARKET / LIMIT)
- Quantity greater than zero
- Price required for LIMIT orders

---

## Logging

Application logs are stored in:

```
logs/trading.log
```

The log file records:

- Application start
- Order requests
- Successful orders
- API errors
- Validation errors

---

## Error Handling

The application handles:

- Invalid user input
- Missing API credentials
- Binance API exceptions
- Unexpected runtime exceptions

---

## Assumptions

- Binance Futures Testnet account is already created.
- Valid Testnet API credentials are configured.
- Internet connection is available.
- Orders are placed on the Binance Futures Testnet only.

---

## Future Improvements

Possible enhancements include:

- Stop Loss and Take Profit orders
- Position management
- Live market price monitoring
- Multiple trading strategies
- Order history dashboard
- Unit testing
- Docker support

---

## Author

**Mohammed Owais Ahmed**

B.Tech Computer Science Engineering

Balaji Institute of Technology & Science

---

## License

This project was developed for educational purposes