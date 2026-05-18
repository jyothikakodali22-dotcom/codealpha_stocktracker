# stock_tracker.py

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

portfolio = {}
total_value = 0

print("📈 Welcome to Stock Portfolio Tracker")
print("Available Stocks and Prices:", stocks)

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()
    
    if stock == "DONE":
        break
    
    if stock in stocks:
        qty = int(input("Enter quantity: "))
        investment = stocks[stock] * qty
        
        portfolio[stock] = portfolio.get(stock, 0) + qty
        total_value += investment
        
        print(f"Added {qty} shares of {stock} worth ${investment}")
    else:
        print("❌ Stock not available!")

print("\n📊 Your Portfolio Summary:")
for s, q in portfolio.items():
    print(f"{s} : {q} shares = ${stocks[s] * q}")

print(f"\n💰 Total Investment Value: ${total_value}")

with open("portfolio_summary.txt", "w") as file:
    file.write("Portfolio Summary\n")
    for s, q in portfolio.items():
        file.write(f"{s} : {q} shares = ${stocks[s] * q}\n")
    file.write(f"\nTotal Investment: ${total_value}")

print("✅ Portfolio saved to portfolio_summary.txt")