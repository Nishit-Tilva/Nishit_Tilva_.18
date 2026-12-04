distance = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A, or 2A): ")
age = int(input("Enter passenger age: "))

if distance <= 0 or distance > 3000:
    print("Error: Distance must be greater than 0 km and up to 3000 km.")
elif age < 1 or age > 120:
    print("Error: Age must be between 1 and 120.")
elif travel_class == "SL":
    base_fare = distance * 0.80
    if age >= 60:
        concession = base_fare * 40 / 100
    elif age < 12:
        concession = base_fare * 50 / 100
    else:
        concession = 0.0
    final_fare = base_fare - concession
    print("\n--- Railway Ticket ---")
    print("Class:      ", travel_class)
    print("Distance:   ", distance, "km")
    print("Age:        ", age)
    print("Base Fare:   ₹" + str(base_fare))
    print("Concession:  ₹" + str(concession))
    print("Final Fare:  ₹" + str(final_fare))
elif travel_class == "3A":
    base_fare = distance * 2.10
    concession = 0.0
    final_fare = base_fare - concession
    print("\n--- Railway Ticket ---")
    print("Class:      ", travel_class)
    print("Distance:   ", distance, "km")
    print("Age:        ", age)
    print("Base Fare:   ₹" + str(base_fare))
    print("Concession:  ₹" + str(concession))
    print("Final Fare:  ₹" + str(final_fare))
elif travel_class == "2A":
    base_fare = distance * 3.00
    concession = 0.0
    final_fare = base_fare - concession
    print("\n--- Railway Ticket ---")
    print("Class:      ", travel_class)
    print("Distance:   ", distance, "km")
    print("Age:        ", age)
    print("Base Fare:   ₹" + str(base_fare))
    print("Concession:  ₹" + str(concession))
    print("Final Fare:  ₹" + str(final_fare))
else:
    print("Error: Invalid travel class. Choose SL, 3A, or 2A.")
