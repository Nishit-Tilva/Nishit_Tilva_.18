attempts = 0
unlocked = False

while attempts < 3 and not unlocked:
    code = input("Enter volunteer secret code: ")
    attempts = attempts + 1
    if code == "FEST26":
        unlocked = True
    else:
        print("Incorrect code.")

if unlocked:
    print("Gate unlocked")

    visitor_count = 0
    visitor_name = input("Enter visitor name (or 'done' to finish): ")

    while visitor_name != "done":
        visitor_count = visitor_count + 1
        print("Welcome, " + visitor_name + "!")
        visitor_name = input("Enter visitor name (or 'done' to finish): ")

    print("Total visitors entered: " + str(visitor_count))
else:
    print("Locked after 3 wrong attempts")