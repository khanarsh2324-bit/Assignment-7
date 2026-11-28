# Assignment-7 | Given Program 10: Create a Shopping Cart Program Using Lists and Dictionaries

cart = []

cart.append({"Item": "Laptop", "Price": 50000})
cart.append({"Item": "Mouse", "Price": 500})
cart.append({"Item": "Keyboard", "Price": 1200})

total = 0

print("Shopping Cart")

for item in cart:
    print(item["Item"], "-", item["Price"])
    total += item["Price"]

print("Total Amount =", total)
