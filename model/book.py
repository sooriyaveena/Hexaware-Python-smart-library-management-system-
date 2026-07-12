import re


class Book:

    def __init__(self, book_id=None, title=None, author=None, isbn=None, category=None, quantity=1, added_at=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.category = category
        self.quantity = quantity
        self.added_at = added_at

    def __str__(self):
        return f"Book ID: {self.book_id}, Title: {self.title}, Author: {self.author}"

    def __repr__(self):
        return f"Book(book_id={self.book_id}, title='{self.title}', isbn='{self.isbn}')"

    def validate(self):
        errors = []
        if not self.title or not self.title.strip():
            errors.append("Book title cannot be empty")
        elif self.title.isdigit():
            errors.append("Book title cannot contain only numbers")
        elif not re.search(r"[A-Za-z0-9]", self.title):
            errors.append("Book title must contain at least one letter or number")
    
        if not self.author or not self.author.strip():
            errors.append("Author name cannot be empty")
        elif self.author.isdigit():
            errors.append("Author name cannot contain only numbers")
        elif not re.search(r"[A-Za-z]", self.author):
            errors.append("Author name must contain at least one alphabet")

        if not self.category or not self.category.strip():
            errors.append("Category cannot be empty")

        if not re.fullmatch(r"[\d-]+", self.isbn or ""):
            errors.append("ISBN can contain only digits and hyphens.")
        else:
            isbn = self.isbn.replace("-", "")
            if not re.fullmatch(r"\d{10,13}", isbn):
                errors.append("ISBN must contain 10 to 13 digits.")

        if self.quantity is None or str(self.quantity).strip() == "":
            errors.append("Quantity cannot be empty")
        else:
            try:
                quantity = int(self.quantity)
                if quantity < 0:
                    errors.append("Quantity cannot be negative")
                else:
                    self.quantity = quantity
            except ValueError:
                errors.append("Quantity must be an integer")
        return errors

    def is_available(self):
        return self.quantity > 0

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "category": self.category,
            "quantity": self.quantity,
            "added_at": self.added_at
        }