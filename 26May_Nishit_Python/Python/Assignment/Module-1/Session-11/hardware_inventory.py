stock = {
    "Steel Nails": 45,
    "PVC Pipe": 28,
    "Brass Lock": 8,
    "Paint Brush": 60,
    "Wall Screw": 15,
    "Switch Board": 7,
}

prices = {
    "Steel Nails": 12,
    "PVC Pipe": 140,
    "Brass Lock": 250,
    "Paint Brush": 45,
    "Wall Screw": 5,
    "Switch Board": 180,
}

print("--- Initial Hardware Stock ---")
for item, units in stock.items():
    print(item + "\t" + str(units) + " units")

while True:
    print("\n--- Hardware Shop Menu ---")
    print("1. Sale")
    print("2. Restock")
    print("3. Report")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        item = input("Enter item name: ")
        qty = int(input("Enter quantity to buy: "))
        if item not in stock:
            print("Not available")
        elif qty > stock[item]:
            print("Not enough stock")
        else:
            stock[item] = stock[item] - qty
            bill = qty * prices[item]
            print("Sold " + str(qty) + " x " + item + " | Bill: ₹" + str(bill) + " | Remaining stock: " + str(stock[item]))

    elif choice == "2":
        item = input("Enter item name to restock: ")
        units = int(input("Enter units to add: "))
        if item in stock:
            stock[item] = stock[item] + units
        else:
            unit_price = int(input("New item - enter price per unit in ₹: "))
            stock[item] = units
            prices[item] = unit_price
        print("Updated units for " + item + ": " + str(stock[item]))

    elif choice == "3":
        print("\n--- Inventory Report ---")
        print("Items with fewer than 10 units:")
        for item, units in stock.items():
            if units < 10:
                print("- " + item + "\t" + str(units) + " units")

        total_units = 0
        for units in stock.values():
            total_units = total_units + units
        print("Total units in stock: " + str(total_units))

        names_line = ""
        for name in stock.keys():
            if names_line == "":
                names_line = name
            else:
                names_line = names_line + ", " + name
        print("All items: " + names_line)

    elif choice == "4":
        print("Closing hardware inventory.")
        break

    else:
        print("Invalid option. Choose 1 to 4.")
