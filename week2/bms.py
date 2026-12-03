books = {}

while True:
    print("\n1. Add Books")
    print("2. View Books")
    print("3. Search Books")
    print("4. Remove Books")
    print("5. Quit")
    choice = input("Enter an option: ").strip()

    if choice == "1":
        title = input("Enter Book Title: ").strip().title()
        if title in books:
            print("This book already exists.")
        else:
            author = input("Enter Author name: ").strip()
            books[title] = {"author": author}
            print("Book added.")

    elif choice == "2":
        if not books:
            print("No books added yet.")
        else:
            for title, info in books.items():
                print(f"{title} - {info['author']}")

    elif choice == "3":
        title = input("Enter Book title to search: ").strip().title()
        if title in books:
            print(f"Found: {title} by {books[title]['author']}")
        else:
            print("Book not found.")

    elif choice == "4":
        title = input("Enter Book title to remove: ").strip().title()
        if title in books:
            del books[title]
            print(f"{title} has been removed.")
        else:
            print(f"{title} not found in the collection.")

    elif choice == "5":
        break

    else:
        print("Invalid option, please try again.")