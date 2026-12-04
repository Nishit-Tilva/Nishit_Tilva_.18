dishes = [
    "Veg Sandwich",
    "Masala Dosa",
    "Paneer Roll",
    "Cold Coffee",
    "Veg Hakka Noodles",
    "Samosa Plate",
    "Chole Bhature",
    "Lemonade",
]

count = 0
print("--- Canteen Menu ---")
for dish in dishes:
    count = count + 1
    print(str(count) + ". " + dish)

prices = [35, 55, 70, 45, 85, 25, 95, 20]

total = 0
costly_count = 0
for price in prices:
    total = total + price
    if price > 60:
        costly_count = costly_count + 1

print("\nTotal of all prices: ₹" + str(total))
print("Dishes costing more than ₹60: " + str(costly_count))

print("\n--- Weekly Offer Slip ---")
for day in range(1, 7):
    discount = 10 + (day - 1) * 5
    print("Day " + str(day) + ": ₹" + str(discount) + " off")

board_name = "Sunrise Campus Canteen"
vowel_count = 0
space_count = 0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1
    elif letter == " ":
        space_count = space_count + 1

print("\nBoard Name: " + board_name)
print("Vowels: " + str(vowel_count))
print("Spaces: " + str(space_count))
