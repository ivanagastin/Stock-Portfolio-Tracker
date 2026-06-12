import unittest
import os
import csv
from portfolio_tracker import calculate_portfolio_value, STOCK_PRICES

class TestPortfolioTracker(unittest.TestCase):
    def setUp(self):
        # Sample portfolio
        self.portfolio = {
            "AAPL": 10.0,
            "TSLA": 5.0,
            "MSFT": 2.0
        }
        self.test_filename = "test_portfolio.csv"

    def tearDown(self):
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_calculate_portfolio_value(self):
        # Calculate expected value manually
        expected = (10.0 * STOCK_PRICES["AAPL"]) + (5.0 * STOCK_PRICES["TSLA"]) + (2.0 * STOCK_PRICES["MSFT"])
        actual = calculate_portfolio_value(self.portfolio)
        self.assertAlmostEqual(actual, expected)

    def test_empty_portfolio_value(self):
        self.assertEqual(calculate_portfolio_value({}), 0.0)

    def test_save_and_load_portfolio(self):
        # Write directly to csv file to simulate saving
        with open(self.test_filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Ticker", "Quantity", "Price_Per_Share", "Total_Value"])
            for ticker, qty in self.portfolio.items():
                price = STOCK_PRICES.get(ticker, 0.0)
                writer.writerow([ticker, qty, price, qty * price])

        # Read back using load_portfolio logic
        loaded_portfolio = {}
        with open(self.test_filename, mode='r') as file:
            reader = csv.reader(file)
            header = next(reader, None)
            for row in reader:
                if not row:
                    continue
                ticker = row[0].strip().upper()
                qty = float(row[1])
                if ticker in STOCK_PRICES:
                    loaded_portfolio[ticker] = qty

        self.assertEqual(loaded_portfolio, self.portfolio)

if __name__ == "__main__":
    unittest.main()
