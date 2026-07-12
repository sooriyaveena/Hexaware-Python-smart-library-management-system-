from dao.book_repository_impl import BookRepositoryImpl
from exception.book_not_found_exception import BookNotFoundException
from util.logger_config import get_logger

logger = get_logger(__name__)


class BookService:

    def __init__(self):
        self.book_repo = BookRepositoryImpl()

    def add_book(self, book):
        book.title = book.title.strip() if book.title else ""
        book.author = book.author.strip() if book.author else ""
        book.isbn = book.isbn.strip() if book.isbn else ""
        book.category = book.category.strip() if book.category else ""
        errors = book.validate()
        if errors:
            raise ValueError("\n".join(errors))
        existing_book = self.book_repo.get_book_by_isbn(book.isbn)
        if existing_book:
            raise ValueError(f"Book with ISBN {book.isbn} already exists.")
        self.book_repo.add_book(book)
        logger.info(f"Book Added | Title={book.title} | ISBN={book.isbn}")

    def get_book_by_id(self, book_id):
        book = self.book_repo.get_book_by_id(book_id)
        if book is None:
            raise BookNotFoundException(f"Book ID {book_id} not found")
        return book

    def get_all_books(self):
        return self.book_repo.get_all_books()

    def search_books(self, keyword):
        keyword = keyword.strip()
        if not keyword:
            raise ValueError("Search keyword cannot be empty.")
        books = self.book_repo.search_books(keyword)
        if not books:
            raise BookNotFoundException( f"No books found for keyword '{keyword}'")
        return books

    def update_book(self, book):
        existing_book = self.book_repo.get_book_by_id(book.book_id)
        if existing_book is None:
            raise BookNotFoundException(f"Book ID {book.book_id} not found")
        book.title = book.title.strip() if book.title else ""
        book.author = book.author.strip() if book.author else ""
        book.isbn = book.isbn.strip() if book.isbn else ""
        book.category = book.category.strip() if book.category else ""
        errors = book.validate()
        if errors:
            raise ValueError("\n".join(errors))
        isbn_book = self.book_repo.get_book_by_isbn(book.isbn)
        if isbn_book and isbn_book.book_id != book.book_id:
            raise ValueError(f"Another book with ISBN {book.isbn} already exists.")
        self.book_repo.update_book(book)
        logger.info(f"Book Updated | ID={book.book_id} | Title={book.title}")

    def delete_book(self, book_id):
        existing_book = self.book_repo.get_book_by_id(book_id)
        if existing_book is None:
            raise BookNotFoundException(f"Book ID {book_id} not found")
        self.book_repo.delete_book(book_id)
        logger.info(f"Book Deleted | ID={book_id}")