# Stock Portfolio Tracker

# Step 1: Define stock prices (hardcoded dictionary)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

# Step 2: Take input from user
portfolio = {}  # dictionary to store stocks and quantities

while True:
    stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not available. Please try again.")
        continue
    try:
        qty = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("Please enter a valid number for quantity.")
        continue

    # Add stock to portfolio
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Step 3: Calculate total investment
print("\n--- Portfolio Summary ---")
total = 0
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    print(f"{stock}: {qty} × {stock_prices[stock]} = {value}")
    total += value

print(f"\nTotal Investment Value = {total}")

# Step 4 (Optional): Save results in a file
with open("portfolio.txt", "w") as f:
    for stock, qty in portfolio.items():
        f.write(f"{stock}: {qty} × {stock_prices[stock]} = {stock_prices[stock] * qty}\n")
    f.write(f"\nTotal Investment Value = {total}")

print("\nPortfolio saved in portfolio.txt")
