customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = int(input("Enter quantity bought: "))
price = float(input("Enter price per unit: "))

amount = quantity * price
gst = amount * 5 / 100
total = amount + gst
whole_rupees = int(total)

print("\"Sardar Kirana Store\"")
print("Customer: " + customer_name + " | Item: " + item_name + " | Qty: " + str(quantity) + "\n")
print("Item Amount:\t₹" + str(amount))
print("GST (5%):\t₹" + str(gst))
print("Final Total:\t₹" + str(total))
print("Whole Rupees:\t₹" + str(whole_rupees))

