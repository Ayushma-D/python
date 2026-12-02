
def book_manager():
    books = []

    while True:
        command = input("\nEnter your command: ").strip()

        if command.upper() == "EXIT":
            print("Exiting book manager.")
            break

        parts = command.split(" ", 1)

        if len(parts) < 2:
            print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
            continue

        action = parts[0].upper()
        details = parts[1].strip()

        if action == "ADD":
            if "," not in details:
                print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
                continue

            title, author = details.split(",", 1)
            title = title.strip()
            author = author.strip()

            if not title or not author:
                print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
                continue

            found = False

            for book in books:
                if book["title"].lower() == title.lower():
                    found = True
                    break

            if found:
                print("Book already exists.")
            else:
                book = {"title": title, "author": author}
                books.append(book)
                print("Book added successfully.")

        elif action == "REMOVE":
            found = False

            for book in books:
                if book["title"].lower() == details.lower():
                    books.remove(book)
                    found = True
                    print("Book removed successfully.")
                    break

            if not found:
                print("Book not found")

        elif action == "SEARCH":
            found = False

            for book in books:
                if book["title"].lower() == details.lower():
                    print(f"Book found: {book['title']} by {book['author']}")
                    found = True
                    break

            if not found:
                print("Book not found")

        else:
            print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")


book_manager()
