# Crypto Trading Bot – Application Task

**Automated Order Execution System for Binance Futures Testnet**

**Candidate:** Mohit Aggarwal | **Project Title:** Binance Futures Order Bot (USDT-M)  
*Market → Limit → Stop-Limit. Simplifying complex trading operations with Python, CLI, and real-time logging.*

---

## 🌟 Overview & Mission

This is a **Command-Line Interface (CLI)** based trading bot developed in **Python** for the **Binance USDT-M Futures Testnet**.

The system is engineered to fulfill all mandatory requirements of the application task, focusing on **stability, security, and clear execution logging**. It includes support for an **advanced order type (Stop-Limit)** for a higher evaluation score.

---

## ✨ Core Functionality

The bot currently supports the following order types, executed via a unified CLI entry point:

- **Market Order (Mandatory)**: Instantly executes an order at the best available price.
- **Limit Order (Mandatory)**: Places an order to be filled at a specific price or better.
- **Stop-Limit Order (Bonus)**: Places a Limit Order when a specified Stop Price is reached.

The underlying system architecture ensures:

- Secure loading of API credentials via a `.env` file.
- Structured logging of all API requests, responses, and errors to `bot.log`.
- Input validation for symbols, quantities, and price parameters.

---

## ⚙️ Technical Setup & Requirements

### Prerequisites

Before running the bot, ensure you have the following installed:

- **Python 3.10+**
- **Git** (for cloning the repository)

### Binance Testnet Setup (API Key Instructions)

1. **Register a Binance Testnet Account**: Access the [Binance Futures Testnet site](https://testnet.binancefuture.com).
2. **Generate Testnet API Keys**: Log in and generate a new set of API Key and Secret for the Futures Testnet.
3. **Crucial**: These keys are separate from your live Binance account and must only be used with the Testnet URL.

---

## 🚀 Deployment Guide

Follow these steps to get the project running locally:

### 1. Clone the Repository
```bash
git clone https://github.com/mohitagg07/mohit-binance-bot.git
cd mohit-binance-bot
```

### 2. Install Dependencies

Install the required Python packages (including `python-binance` and `python-dotenv`):
```bash
pip install -r requirements.txt
```

### 3. Configure API Credentials

Create a file named `.env` in the project's root directory (same level as `src/`). This file is used to securely load your credentials and is added to the `.gitignore` for security.
```env
# .env file content
BINANCE_API_KEY=YOUR_TESTNET_API_KEY_HERE
BINANCE_API_SECRET=YOUR_TESTNET_API_SECRET_HERE
```

Replace the placeholders with the Testnet API Key and Secret you generated in the prerequisites step.

---

## 💻 Usage (Running the Bot)

The bot is executed using Python's module running command. All order types are accessed through the primary entry point: `python -m src.cli`.

### Command Structure
```bash
python -m src.cli [ORDER_TYPE] [SYMBOL] [SIDE] [QUANTITY] [PRICE] [STOP_PRICE]
```

### 1. Market Order (Immediate Execution)

| Parameter   | Example   | Description                  |
|-------------|-----------|------------------------------|
| ORDER_TYPE  | `market`  | The Market order command.    |
| SYMBOL      | `BTCUSDT` | The trading pair.            |
| SIDE        | `BUY` or `SELL` | Order side.        |
| QUANTITY    | `0.01`    | Amount of the base asset.    |

**Example (Market Buy):**
```bash
python -m src.cli market BTCUSDT BUY 0.01
```

### 2. Limit Order (Pending Execution)

| Parameter   | Example   | Description                                |
|-------------|-----------|--------------------------------------------|
| ORDER_TYPE  | `limit`   | The Limit order command.                   |
| PRICE       | `70000`   | The price at which the order should execute. |

**Example (Limit Sell):**
```bash
python -m src.cli limit BTCUSDT SELL 0.01 70000
```

### 3. Stop-Limit Order (Bonus)

| Parameter   | Example     | Description                                      |
|-------------|-------------|--------------------------------------------------|
| ORDER_TYPE  | `stoplimit` | The Stop-Limit order command.                    |
| STOP_PRICE  | `68000`     | Price that triggers the order (Stop Price).      |
| PRICE       | `67000`     | The limit price when the stop is hit (Limit Price). |

**Example (Stop-Limit Sell):**  
The order will trigger when BTC reaches 68000, placing a limit sell order at 67000.
```bash
python -m src.cli stoplimit BTCUSDT SELL 0.01 68000 67000
```

---

## 📁 Project Structure
```
mohit-binance-bot/
├── src/
│   ├── advanced/
│   │   └── stop_limit.py        # Stop-Limit logic
│   ├── cli.py                   # CLI entry point (handles commands)
│   ├── client_wrapper.py        # Binance client initialization and helper
│   ├── limit_orders.py          # Limit order implementation
│   ├── market_orders.py         # Market order implementation
│   └── utils.py                 # Logging configuration and validation helpers
│
├── .env                         # API credentials (REQUIRED - ignored by Git)
├── README.md                    # This file (Setup, dependencies, usage)
├── requirements.txt             # Project dependencies
├── bot.log                      # Structured log file of all bot actions and errors
└── report.pdf                   # Analysis and verification report
```

---

## 📜 Logging

All interactions with the Binance API, including successful order placements, full API responses, and critical errors (like validation or connection issues), are recorded in a structured, timestamped format in the `bot.log` file located in the project root. This ensures a clear audit trail of the bot's operation.

---




**Mohit Aggarwal**  
[GitHub Profile](https://github.com/mohitagg07)
