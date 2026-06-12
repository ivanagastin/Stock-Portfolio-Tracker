import csv
import os

# Hardcoded catalog of stocks and their current prices per share
STOCK_PRICES = {
    "AAPL": 180.50,
    "TSLA": 250.75,
    "MSFT": 420.20,
    "GOOGL": 175.40,
    "AMZN": 185.10,
    "NVDA": 120.80,
    "META": 500.60,
    "NFLX": 650.30,
    "AMD": 160.25,
    "COIN": 220.10
}

DEFAULT_FILENAME = "portfolio.csv"

def print_header(title):
    """Utility to print a stylized header."""
    print("\n" + "=" * 50)
    print(f" {title.upper()} ".center(50, "="))
    print("=" * 50)

def display_catalog():
    """Displays the available stocks and their hardcoded prices."""
    print_header("Available Stock Prices")
    print(f"{'Ticker':<10} | {'Price per Share':<15}")
    print("-" * 30)
    for ticker, price in sorted(STOCK_PRICES.items()):
        print(f"{ticker:<10} | ${price:>14.2f}")
    print("-" * 30)

def calculate_portfolio_value(portfolio):
    """Calculates the total value of the portfolio."""
    total_val = 0.0
    for ticker, qty in portfolio.items():
        price = STOCK_PRICES.get(ticker, 0.0)
        total_val += qty * price
    return total_val

def display_portfolio(portfolio):
    """Displays the current holdings and total portfolio value."""
    print_header("Your Portfolio Holdings")
    
    if not portfolio:
        print("\nYour portfolio is currently empty.")
        print("Use option 2 to add stocks to your portfolio.")
        print("-" * 50)
        return

    total_value = calculate_portfolio_value(portfolio)
    
    # Table headers
    print(f"{'Ticker':<8} | {'Quantity':<10} | {'Price':<10} | {'Value':<12} | {'Weight':<6}")
    print("-" * 55)
    
    for ticker, qty in sorted(portfolio.items()):
        price = STOCK_PRICES.get(ticker, 0.0)
        value = qty * price
        weight = (value / total_value * 100) if total_value > 0 else 0
        print(f"{ticker:<8} | {qty:<10.2f} | ${price:>8.2f} | ${value:>10.2f} | {weight:>5.1f}%")
        
    print("-" * 55)
    print(f"{'TOTAL PORTFOLIO VALUE:':<34} ${total_value:>16.2f}")
    print("-" * 55)

def add_stock(portfolio):
    """Prompts user to add or update stock holdings."""
    print_header("Add or Update Holdings")
    
    # Display catalog first so user knows what's available
    print("Available tickers: " + ", ".join(sorted(STOCK_PRICES.keys())))
    print()
    
    ticker = input("Enter Stock Ticker (e.g., AAPL): ").strip().upper()
    if ticker not in STOCK_PRICES:
        print(f"\n[Error] '{ticker}' is not in our stock price catalog.")
        print("Please choose a supported stock or view the catalog.")
        return

    qty_str = input(f"Enter quantity of {ticker} shares: ").strip()
    try:
        qty = float(qty_str)
        if qty < 0:
            print("\n[Error] Quantity cannot be negative.")
            return
    except ValueError:
        print("\n[Error] Invalid quantity. Please enter a valid number.")
        return

    # Add or update
    if qty == 0:
        if ticker in portfolio:
            del portfolio[ticker]
            print(f"\n[Success] Removed {ticker} from your portfolio.")
        else:
            print(f"\n[Info] {ticker} not in portfolio. Nothing changed.")
    else:
        portfolio[ticker] = qty
        print(f"\n[Success] Updated {ticker} holding to {qty:.2f} shares.")

def save_portfolio(portfolio):
    """Saves portfolio to a CSV file."""
    print_header("Save Portfolio")
    if not portfolio:
        print("\nYour portfolio is empty. Nothing to save.")
        return
        
    filename = input(f"Enter filename to save to (default: {DEFAULT_FILENAME}): ").strip()
    if not filename:
        filename = DEFAULT_FILENAME

    try:
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Write header
            writer.writerow(["Ticker", "Quantity", "Price_Per_Share", "Total_Value"])
            # Write rows
            for ticker, qty in sorted(portfolio.items()):
                price = STOCK_PRICES.get(ticker, 0.0)
                writer.writerow([ticker, qty, price, qty * price])
        print(f"\n[Success] Portfolio successfully saved to {filename}")
    except Exception as e:
        print(f"\n[Error] Failed to save portfolio: {e}")

def load_portfolio():
    """Loads portfolio from a CSV file and returns the loaded portfolio dictionary."""
    print_header("Load Portfolio")
    filename = input(f"Enter filename to load from (default: {DEFAULT_FILENAME}): ").strip()
    if not filename:
        filename = DEFAULT_FILENAME

    if not os.path.exists(filename):
        print(f"\n[Error] File '{filename}' not found.")
        return None

    loaded_portfolio = {}
    try:
        with open(filename, mode='r') as file:
            reader = csv.reader(file)
            # Skip header row if it exists
            header = next(reader, None)
            
            # Check if headers match expected values
            if header and len(header) > 0 and header[0].lower() != "ticker":
                # The first row might not be a header but actual data
                # Rewind
                file.seek(0)
            
            for row in reader:
                if not row or len(row) < 2:
                    continue
                ticker = row[0].strip().upper()
                qty_str = row[1].strip()
                try:
                    qty = float(qty_str)
                    if ticker in STOCK_PRICES:
                        loaded_portfolio[ticker] = qty
                    else:
                        print(f"[Warning] Ignored '{ticker}' from file because it's not in the catalog.")
                except ValueError:
                    print(f"[Warning] Skipped row with invalid quantity: {row}")
        print(f"\n[Success] Loaded portfolio from {filename}")
        return loaded_portfolio
    except Exception as e:
        print(f"\n[Error] Failed to load portfolio: {e}")
        return None

def main():
    portfolio = {}
    
    while True:
        print("\n" + "=" * 50)
        print(" STOCK PORTFOLIO TRACKER ".center(50, "*"))
        print("=" * 50)
        print("1. View Available Stock Catalog")
        print("2. Add/Update Stock Holdings")
        print("3. View Current Portfolio Valuation")
        print("4. Save Portfolio to File (.csv)")
        print("5. Load Portfolio from File (.csv)")
        print("6. Exit")
        print("=" * 50)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            display_catalog()
        elif choice == "2":
            add_stock(portfolio)
        elif choice == "3":
            display_portfolio(portfolio)
        elif choice == "4":
            save_portfolio(portfolio)
        elif choice == "5":
            loaded = load_portfolio()
            if loaded is not None:
                portfolio = loaded
        elif choice == "6":
            print("\nThank you for using Stock Portfolio Tracker. Goodbye!")
            break
        else:
            print("\n[Error] Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
