rows = int(input("Enter number of rows (1 to 8): "))

if rows < 1 or rows > 8:
    print("Error: Please enter a number between 1 and 8.")
else:
    # Right-angled star triangle
    row = 1
    while row <= rows:
        col = 1
        while col <= row:
            print("*", end="")
            col = col + 1
        print()
        row = row + 1

    print()

    # Inverted star triangle
    row = rows
    while row >= 1:
        col = 1
        while col <= row:
            print("*", end="")
            col = col + 1
        print()
        row = row - 1
