# Stock Portfolio Tracker

A simple, interactive command-line Stock Portfolio Tracker built with Python. It allows users to track their stock investments based on a hardcoded catalog of real-time stock prices.

## Features

- **Interactive Menu**: Easy to navigate CLI menu.
- **Stock Price Catalog**: View available stock symbols (e.g., AAPL, TSLA, MSFT) and their prices.
- **Holdings Management**: Add new stocks, update share quantities, or remove stocks from your portfolio.
- **Real-Time Valuation**: View a detailed, tabular summary of your portfolio holdings, including:
  - Ticker Symbol
  - Share Quantity
  - Current Price per Share
  - Value of individual holding
  - Portfolio Weight percentage (%)
  - Total portfolio valuation
- **Import / Export**: Save your portfolio configuration to a `.csv` file and reload it in future sessions.

## File Structure

- `portfolio_tracker.py`: Main application code containing CLI loop, logic for valuation, and saving/loading.
- `test_portfolio_tracker.py`: Unit tests verifying core business logic.
- `README.md`: Project documentation.

## How to Run

To start the tracker, run the following command in your terminal:

```bash
python portfolio_tracker.py
```

### Example Walkthrough:
1. Select option `1` to view available stocks.
2. Select option `2` to add a stock (e.g., Ticker: `AAPL`, Quantity: `10`).
3. Select option `3` to view your current portfolio valuation.
4. Select option `4` to save your portfolio to `portfolio.csv`.
5. Select option `6` to exit.

## Running Tests

To run the unit tests and verify code correctness:

```bash
python -m unittest test_portfolio_tracker.py
```
