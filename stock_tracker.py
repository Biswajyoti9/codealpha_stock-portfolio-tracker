import csv

# Hardcoded example prices per share (not live market data)
stock_prices = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 400, "AMZN": 170}

portfolio = {}  # stock name -> quantity

print("Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices))

while True:
    name = input("\nEnter stock name (or 'done' to finish): ").strip().upper()

    if name == "DONE":
        break
    if name not in stock_prices:
        print("Stock not found. Choose from the list above.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Quantity must be a whole number.")
        continue

    if quantity <= 0:
        print("Quantity must be more than 0.")
        continue

    # Add to any quantity already entered for this stock
    portfolio[name] = portfolio.get(name, 0) + quantity

if not portfolio:
    print("No stocks entered.")
else:
    total = 0
    rows = []

    print("\n--- Your Portfolio ---")
    for name, quantity in portfolio.items():
        price = stock_prices[name]
        value = price * quantity
        total += value
        rows.append([name, quantity, price, value])
        print(f"{name}: {quantity} x ${price} = ${value}")

    print("Total investment: $", total, sep="")

    if input("\nSave to portfolio.csv? (y/n): ").strip().lower() == "y":
        with open("portfolio.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            writer.writerows(rows)
            writer.writerow(["Total", "", "", total])
        print("Saved to portfolio.csv")
