shelf = [
    "The Midnight Lantern",
    "Echoes of Old Jaipur",
    "Clockwork Monsoon",
    "Letters from Gir",
    "The Glass Observatory",
    "Paper Boats at Dusk",
    "Silver Banyan",
    "Whispers in the Courtyard",
]

while True:
    print("\n--- Library Register Menu ---")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Add book")
    print("4. Remove last title")
    print("5. Sort shelf")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        print("\nCurrent Shelf:")
        if len(shelf) == 0:
            print("(Shelf is empty)")
        else:
            for book in shelf:
                print("- " + book)

    elif choice == "2":
        title = input("Enter book title to issue: ")
        if title in shelf:
            shelf.remove(title)
            print("Issued: " + title)
        else:
            print("Title not on the shelf: " + title)

    elif choice == "3":
        title = input("Enter book title to add: ")
        pos = int(input("Enter position (0 for top of shelf, any other number for end): "))
        if pos == 0:
            shelf.insert(0, title)
        else:
            shelf.append(title)
        print("Updated Shelf:")
        for book in shelf:
            print("- " + book)

    elif choice == "4":
        if len(shelf) > 0:
            removed = shelf.pop()
            print("Removed last title: " + removed)
        else:
            print("Shelf is empty")

    elif choice == "5":
        z_to_a = sorted(shelf, reverse=True)
        print("\nShelf Z to A (preview):")
        for book in z_to_a:
            print("- " + book)

        shelf.sort()
        print("\nShelf sorted A to Z:")
        for book in shelf:
            print("- " + book)

    elif choice == "6":
        print("Exiting library register.")
        break

    else:
        print("Invalid option. Choose 1 to 6.")
