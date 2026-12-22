import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 380,
    "AMZN": 175
}

portfolio = []
total_investment = 0

print("--- Stock Portfolio Tracker ---")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' when finished.\n")


while True:
    stock = input("Enter stock ticker (e.g., AAPL): ").strip().upper()
    
    if stock == "DONE":
        break
        
    if stock not in stock_prices:
        print(f"'{stock}' not found in available stocks. Please try again.\n")
        continue
        
    try:
        quantity = int(input(f"Enter quantity for {stock}: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.\n")
            continue
    except ValueError:
        print("Invalid input. Please enter a whole number.\n")
        continue

    price = stock_prices[stock]
    value = price * quantity
    total_investment += value
    
    portfolio.append({
        "Stock": stock,
        "Quantity": quantity,
        "Price": price,
        "Value": value
    })
    print(f"Added {quantity} shares of {stock} (${value}).\n")


print("\n--- Portfolio Summary ---")
for item in portfolio:
    print(f"{item['Stock']}: {item['Quantity']} shares @ ${item['Price']} = ${item['Value']}")
print(f"Total Investment Value: ${total_investment}")


if portfolio:
    save_choice = input("\nSave results to a file? (txt / csv / no): ").strip().lower()
    
    if save_choice == "txt":
        with open("portfolio.txt", "w") as file:
            file.write("--- Portfolio Summary ---\n")
            for item in portfolio:
                file.write(f"{item['Stock']}: {item['Quantity']} shares @ ${item['Price']} = ${item['Value']}\n")
            file.write(f"Total Investment Value: ${total_investment}\n")
        print("Saved to portfolio.txt")
        
    elif save_choice == "csv":
        with open("portfolio.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["Stock", "Quantity", "Price", "Value"])
            writer.writeheader()
            writer.writerows(portfolio)
            writer.writerow({"Stock": "TOTAL", "Quantity": "", "Price": "", "Value": total_investment})
        print("Saved to portfolio.csv")