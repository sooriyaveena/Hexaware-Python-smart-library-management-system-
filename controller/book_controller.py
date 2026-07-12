from service.book_service import BookService
from exception.book_not_found_exception import BookNotFoundException
from util.decorators import admin_or_librarian_required

class BookController:

    def __init__(self):
        self.book_service = BookService()

    @admin_or_librarian_required
    def add_book(self, book):
        try:
            self.book_service.add_book(book)
            print("Book Added Successfully")
        except ValueError as e:
            print(e)
        except Exception:
            print("Unable to add book. Please try again.")

    def get_book_by_id(self, book_id):
        try:
            return self.book_service.get_book_by_id(book_id)
        except BookNotFoundException as e:
            print(e)
            return None
        except Exception:
            print("Unable to fetch book.")
            return None

    def get_all_books(self):
        try:
            return self.book_service.get_all_books()
        except Exception:
            print("Unable to fetch books.")
            return []

    def search_books(self, keyword):
        try:
            return self.book_service.search_books(keyword)
        except BookNotFoundException as e:
            print(e)
            return []
        except ValueError as e:
            print(e)
            return []
        except Exception:
            print("Unable to search books.")
            return []

    @admin_or_librarian_required
    def update_book(self, book):
        try:
            self.book_service.update_book(book)
            print("Book Updated Successfully")
        except BookNotFoundException as e:
            print(e)
        except ValueError as e:
            print(e)
        except Exception:
            print("Unable to update book.")

    @admin_or_librarian_required
    def delete_book(self, book_id):
        try:
            self.book_service.delete_book(book_id)
            print("Book Deleted Successfully")
        except BookNotFoundException as e:
            print(e)
        except ValueError as e:
            print(e)
        except Exception:
            print("Cannot delete a book that is currently issued.")