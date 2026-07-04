# Dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 320,
    "AMZN": 140
}

total_value = 0

print("===================================")
print("    STOCK PORTFOLIO TRACKER")
print("===================================")

while True:
    stock = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock] * quantity
        total_value += investment

        print(f"{stock} Investment = ${investment}")
    else:
        print("Stock not available.")

print("\n===================================")
print("Total Investment Value = $", total_value)
print("===================================")