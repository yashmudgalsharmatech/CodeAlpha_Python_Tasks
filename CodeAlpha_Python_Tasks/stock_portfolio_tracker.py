# Task 2: Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 135
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' when you finish adding stocks.\n")

while True:
    symbol = input("Enter stock symbol (e.g., AAPL): ").upper().strip()
    
    if symbol == "DONE":
        break
        
    if symbol not in stock_prices:
        print("Stock not in our list. Please choose from the available symbols.\n")
        continue
        
    try:
        quantity = int(input(f"Enter quantity for {symbol}: "))
        if quantity <= 0:
            print("Please enter a positive number.\n")
            continue
    except ValueError:
        print("Invalid input. Please enter a whole number for quantity.\n")
        continue
        
    cost = stock_prices[symbol] * quantity
    if symbol in portfolio:
        prev_qty, prev_cost = portfolio[symbol]
        portfolio[symbol] = (prev_qty + quantity, prev_cost + cost)
    else:
        portfolio[symbol] = (quantity, cost)
        
    total_investment += cost
    print(f"Added {quantity} shares of {symbol} (${cost})\n")

print("\n--- Portfolio Summary ---")
for stock, (qty, cost) in portfolio.items():
    print(f"{stock}: {qty} shares = ${cost}")

print(f"Total Investment Value: ${total_investment}")

save_option = input("\nDo you want to save this summary to a file? (yes/no): ").lower().strip()
if save_option == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("-----------------------\n")
        for stock, (qty, cost) in portfolio.items():
            file.write(f"{stock}: {qty} shares = ${cost}\n")
        file.write(f"\nTotal Investment Value: ${total_investment}\n")
    print("Summary saved to portfolio_summary.txt!")
