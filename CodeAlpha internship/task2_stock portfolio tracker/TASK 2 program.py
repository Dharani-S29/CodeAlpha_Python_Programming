stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170
}

total = 0

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stocks:
        investment = stocks[name] * quantity
        total += investment
        print("Investment:", investment)
    else:
        print("Stock not available!")

print("Total Investment:", total)

print("----------------------")
print("Total Investment:", total)
print("Portfolio calculation completed!")
