stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "WIPRO": 500,
    "GOOGLE": 180,
    "AMAZON": 200
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Please enter a positive quantity!")
            continue

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print("Investment Value:", investment)

    else:
        print("Stock not available!")

print("\nTotal Portfolio Investment:", total_investment)
print("Thank you!")