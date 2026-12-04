total_tiffins = 0
total_bill = 0

while True:
    customer_name = input("Enter customer name (or 'stop' to finish): ")
    if customer_name == "stop":
        break

    plan = int(input("Enter plan (1: Regular ₹60, 2: Jain ₹70, 3: Special ₹90): "))
    if plan == 1:
        rate = 60
    elif plan == 2:
        rate = 70
    elif plan == 3:
        rate = 90
    else:
        print("Error: Invalid plan number. Order not counted.")
        continue

    tiffins = int(input("Enter number of tiffins: "))

    if tiffins >= 10:
        pass

    total_tiffins = total_tiffins + tiffins
    total_bill = total_bill + (tiffins * rate)

    if total_tiffins >= 20:
        print("Kitchen full")
        break

print("Total tiffins ordered: " + str(total_tiffins))
print("Total bill: ₹" + str(total_bill))
