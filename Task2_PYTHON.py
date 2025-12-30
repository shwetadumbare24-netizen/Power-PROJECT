
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0

print("Enter stock details (type 'done' to finish):")

while True:
    stock = input("Enter stock name: ").upper()
    
    if stock == "DONE":
        break
    
    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock] * quantity
        total_investment += investment
        print(f"Added {stock}: ${investment}")
    else:
        print("Stock not available!")

print("\nTotal Investment Value: $", total_investment)


save = input("Do you want to save the result? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write(f"Total Investment Value: ${total_investment}")
    print("Result saved in portfolio.txt")
