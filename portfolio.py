import csv
import os

# File to store portfolio
FILE_NAME = "portfolio.csv"

# Load existing portfolio from CSV (if file exists)
portfolio = {}

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip header
        for row in reader:
            stock, qty, price = row
            portfolio[stock] = [int(qty), float(price)]
    print("✅ Portfolio loaded from file.\n")
else:
    # Default predefined stocks
    portfolio = {
        "AAPL": [10, 180],   # Apple
        "TSLA": [6, 250]     # Tesla
    }
    print("📊 No saved portfolio found. Starting with default stocks.\n")

print("AAPL and TSLA are predefined. You can add more (like GOOGL, MSFT, etc.)\n")

# Add new stocks
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        price = float(input(f"Enter price per share of {stock}: $"))
        portfolio[stock] = [quantity, price]
    except ValueError:
        print("⚠️ Please enter valid numeric values for quantity and price.\n")

# Save updated portfolio to CSV
with open(FILE_NAME, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Stock", "Quantity", "Price"])
    for stock, (qty, price) in portfolio.items():
        writer.writerow([stock, qty, price])

print(f"\n💾 Portfolio saved to '{FILE_NAME}' successfully!\n")

# Display portfolio summary
print("📈 Stock Portfolio Summary\n")
print(f"{'Stock':<10}{'Quantity':<10}{'Price':<10}{'Total Value':<15}")
print("-" * 45)

total_investment = 0

for stock, (qty, price) in portfolio.items():
    total_value = qty * price
    total_investment += total_value
    print(f"{stock:<10}{qty:<10}{price:<10.2f}{total_value:<15.2f}")

print("-" * 45)
print(f"💰 Total Investment: ${total_investment:.2f}")
