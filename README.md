# Binance Futures Testnet Trading Bot

## Overview

A Python CLI application for placing BUY and SELL orders on Binance Futures Testnet (USDT-M).

Supports:

* MARKET Orders
* LIMIT Orders
* BUY and SELL operations
* Input validation
* Logging
* Error handling

## Requirements

Python 3.10+

## Installation

```bash
git clone <repository_url>
cd trading_bot

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Configuration

Create a `.env` file:

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
```

## Usage

### Market Order

```bash
python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

### Limit Order

```bash
python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 150000
```

## Project Structure

```
trading_bot/
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
├── cli.py
├── README.md
├── requirements.txt
└── .env
```

## Features

* Binance Futures Testnet integration
* BUY and SELL orders
* MARKET and LIMIT order support
* Structured codebase
* Logging
* Exception handling

## Assumptions

* Binance Futures Testnet account is active.
* Valid API credentials are configured in `.env`.
* User has testnet balance available.
