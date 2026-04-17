# SPY Data Pipeline

## Overview
This project builds a simple, end-to-end data pipeline for SPY (S&P 500 ETF), covering data ingestion, transformation, signal generation, and backtesting.

The goal is to create a reusable framework for experimenting with trading strategies using clean and modular pipeline design.

---

## Pipeline Flow

Data Ingestion → Transformation → Storage → Signal Generation → Backtesting → Visualization

---

## Features

- Fetches historical SPY data using yfinance
- Cleans and normalizes raw market data
- Computes technical indicators (moving averages)
- Implements a moving average crossover strategy
- Backtests strategy performance against market returns
- Visualizes signals and performance

---

## Current Implementation

### Data Ingestion
- Source: Yahoo Finance (via yfinance)
- Ticker: SPY
- Frequency: Daily

### Feature Engineering
- 5-day moving average (MA 5)
- 10-day moving average (MA 10)
- Daily returns

### Signal Logic
- Buy when MA 5 crosses above MA 10
- Sell when MA 5 crosses below MA 10

### Backtesting
- Tracks position based on signals
- Computes strategy returns
- Compares against buy-and-hold

---

## Sample Output

- Price chart with buy/sell signals
- Strategy vs market performance chart

---

## Next Steps

- Refactor pipeline into modular components
- Add additional strategies (trend filters, volatility filters)
- Improve performance metrics (drawdown, Sharpe ratio)
- Extend to multiple tickers

---

## Learnings

- Importance of separating pipeline stages (ingestion, transform, etc.)
- Handling time-series data with lag (shift)
- Translating trading logic into code