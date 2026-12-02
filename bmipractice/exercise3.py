book_collection = []
# Add a book
def add_book(title, author):

    for book in book_collection:
        if book["title"].lower() == title.lower():
            print("Book already exists")
            return
    book = {
        "title": title,
        "author": author
    }
    book_collection.append(book)
    print("Book added successfully")

# Remove a book
def remove_book(title):

    for book in book_collection:
        if book["title"].lower() == title.lower():
            book_collection.remove(book)
            print("Book removed successfully")
            return
    print("Book not found")


# Search for a book
def search_book(title):
    for book in book_collection:
        if book["title"].lower() == title.lower():
            print(f"Book found: {book['title']} by {book['author']}")
            return
    print("Book not found")

# Main program
while True:
    command = input("\nEnter command: ").strip()

    if command.upper() == "EXIT":
        print("Goodbye!")
        break
    elif command.upper().startswith("ADD "):
        details = command[4:]

        if "," in details:
            title, author = details.split(",", 1)
            add_book(title.strip(), author.strip())
        else:
            print("Invalid input.")

    elif command.upper().startswith("REMOVE "):
        title = command[7:]
        remove_book(title.strip())

    elif command.upper().startswith("SEARCH "):
        title = command[7:]
        search_book(title.strip())

    else:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")