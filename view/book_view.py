class BookView:

    @staticmethod
    def display_book_menu():
        print("\n===== BOOK MANAGEMENT =====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Back")

    @staticmethod
    def get_book_details():
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        isbn = input("Enter ISBN: ")
        category = input("Enter Category: ")
        quantity = input("Enter Quantity: ")
        return title, author, isbn, category, quantity

    @staticmethod
    def get_book_id():
        while True:
            try:
                return int(input("Enter Book ID: "))
            except ValueError:
                print("Book ID must be a valid integer.")

    @staticmethod
    def get_updated_book_details(book):
        print(f"Current Title: {book.title}")
        title = input("Enter New Title (Press Enter to keep current): ")
        print(f"Current Author: {book.author}")
        author = input("Enter New Author (Press Enter to keep current): ")
        print(f"Current ISBN: {book.isbn}")
        isbn = input("Enter New ISBN (Press Enter to keep current): ")
        print(f"Current Category: {book.category}")
        category = input("Enter New Category (Press Enter to keep current): ")
        print(f"Current Quantity: {book.quantity}")
        quantity = input("Enter New Quantity (Press Enter to keep current): ")
        if quantity == "":
            quantity = book.quantity
        return (
            title if title else book.title,
            author if author else book.author,
            isbn if isbn else book.isbn,
            category if category else book.category,
            quantity,
        )

    @staticmethod
    def get_search_keyword():
        return input("Enter Title / Author / ISBN / Category: ")

    @staticmethod
    def display_book(book):
        print("\nBook Details")
        print("-" * 40)
        print(book)

    @staticmethod
    def display_books(books):
        if not books:
            return
        print("\nBook List")
        print("-" * 40)
        for book in books:
            print(book)

    @staticmethod
    def display_message(message):
        print(message)