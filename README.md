# day-trading-scanner
Python CLI scanner for screening intraday trading opportunities using free market data.
# Day Trading Scanner

A small Python CLI that downloads recent 5-minute market bars and ranks a watchlist
using price momentum, relative volume, and intrabar range.

## Setup

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

```bash
# Scan the default watchlist
day-trader

# Scan selected symbols
day-trader AAPL MSFT NVDA

# Show fewer results
day-trader TSLA AMD -n 5
```

The scanner uses Yahoo Finance data through `yfinance`. Availability, delayed data,
rate limits, symbol support, and data quality vary; always independently verify
quotes and broker information.

## Score

The ranking is:

```text
absolute latest-bar change * 2
+ relative volume * 10
- latest-bar range percentage
```

This is a screening heuristic, not a predictive model or a trading recommendation.
