stocks = {
    "APPLE": 180,
    "TESLA": 250,
    "MSOFT": 400,
    "GOOGLE": 170
}

total = 0

print ("Stock Portfolio Tracke")

while True:

    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:

        quantity = int(input("Enter quantity: "))

        investment = stocks[stock] * quantity

        total = total + investment

        print("Stock:", stock)
        print("Investment:", investment)

    else:
        print("Stock not found!")

print("Total Investment:", total)