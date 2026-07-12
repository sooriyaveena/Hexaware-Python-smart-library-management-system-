import pytest
from unittest.mock import MagicMock

from model.book import Book
from dao.book_repository_impl import BookRepositoryImpl



@pytest.fixture
def valid_book():
    return Book(
        title="Clean Code",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )


def test_valid_book(valid_book):
    assert valid_book.validate() == []


def test_invalid_book():
    book = Book(
        title="",
        author="",
        isbn="abc",
        category="",
        quantity=-1
    )
    assert len(book.validate()) > 0


def test_empty_title():
    book = Book(
        title="",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )
    assert "Book title cannot be empty" in book.validate()


def test_none_title():
    book = Book(
        title=None,
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )
    assert "Book title cannot be empty" in book.validate()


def test_blank_title():
    book = Book(
        title="     ",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )
    assert "Book title cannot be empty" in book.validate()


def test_empty_author():
    book = Book(
        title="Python",
        author="",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )
    assert "Author name cannot be empty" in book.validate()


def test_none_author():
    book = Book(
        title="Python",
        author=None,
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )
    assert "Author name cannot be empty" in book.validate()


def test_blank_author():
    book = Book(
        title="Python",
        author="   ",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )
    assert "Author name cannot be empty" in book.validate()


def test_invalid_isbn_letters():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="ABC123XYZ",
        category="Programming",
        quantity=5
    )
    assert "ISBN can contain only digits and hyphens." in book.validate()


def test_invalid_isbn_short():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="12345",
        category="Programming",
        quantity=5
    )
    assert "ISBN must contain 10 to 13 digits." in book.validate()


def test_invalid_isbn_long():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="12345678901234",
        category="Programming",
        quantity=5
    )
    assert "ISBN must contain 10 to 13 digits." in book.validate()

def test_none_isbn():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn=None,
        category="Programming",
        quantity=5
    )
    assert "ISBN can contain only digits and hyphens." in book.validate()

def test_empty_category():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="",
        quantity=5
    )
    assert "Category cannot be empty" in book.validate()


def test_none_category():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category=None,
        quantity=5
    )
    assert "Category cannot be empty" in book.validate()


def test_negative_quantity():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=-5
    )
    assert "Quantity cannot be negative" in book.validate()


def test_zero_quantity():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=0
    )
    assert book.validate() == []
    assert book.is_available() is False


def test_positive_quantity():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=10
    )
    assert book.validate() == []
    assert book.is_available() is True


def test_multiple_validation_errors():
    book = Book(
        title="",
        author="",
        isbn="abc",
        category="",
        quantity=-10
    )
    errors = book.validate()
    assert len(errors) >= 4



def test_book_available():
    book = Book(quantity=5)
    assert book.is_available() is True


def test_book_not_available():
    book = Book(quantity=0)
    assert book.is_available() is False


def test_to_dict():
    book = Book(
        book_id=1,
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )
    data = book.to_dict()
    assert data["book_id"] == 1
    assert data["title"] == "Python"
    assert data["author"] == "Robert Martin"
    assert data["isbn"] == "9780132350884"
    assert data["category"] == "Programming"
    assert data["quantity"] == 5


def test_book_str():
    book = Book(
        book_id=1,
        title="Python",
        author="Robert Martin"
    )
    assert str(book) == "Book ID: 1, Title: Python, Author: Robert Martin"


def test_book_repr():
    book = Book(
        book_id=1,
        title="Python",
        isbn="9780132350884"
    )
    assert repr(book) == "Book(book_id=1, title='Python', isbn='9780132350884')"



def test_add_book(valid_book):
    repo = BookRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    repo.add_book(valid_book)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()


def test_get_book_by_id():
    repo = BookRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchone.return_value = (
        1,
        "Clean Code",
        "Robert Martin",
        "9780132350884",
        "Programming",
        5
    )
    book = repo.get_book_by_id(1)
    assert book is not None
    assert book.book_id == 1
    assert book.title == "Clean Code"
    assert book.author == "Robert Martin"
    assert book.isbn == "9780132350884"


def test_update_book():
    repo = BookRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    book = Book(
        book_id=1,
        title="Effective Python",
        author="Brett Slatkin",
        isbn="9780134034287",
        category="Programming",
        quantity=10
    )
    repo.update_book(book)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()


def test_delete_book():
    repo = BookRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    repo.delete_book(1)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()


def test_get_book_by_isbn():
    repo = BookRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchone.return_value = (
        1,
        "Clean Code",
        "Robert Martin",
        "9780132350884",
        "Programming",
        5
    )
    book = repo.get_book_by_isbn("9780132350884")
    assert book is not None
    assert book.isbn == "9780132350884"


def test_quantity_string():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity="five"
    )
    assert "Quantity must be an integer" in book.validate()


def test_quantity_none():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=None
    )
    assert "Quantity cannot be empty" in book.validate()





def test_isbn_exactly_10_digits():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="1234567890",
        category="Programming",
        quantity=5
    )

    assert book.validate() == []


def test_isbn_exactly_13_digits():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="1234567890123",
        category="Programming",
        quantity=5
    )

    assert book.validate() == []


def test_title_with_special_characters():
    book = Book(
        title="Python Programming (3rd Edition)",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )

    assert book.validate() == []


def test_author_with_spaces():
    book = Book(
        title="Python",
        author="Robert C. Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )

    assert book.validate() == []


def test_category_with_spaces():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category=" Artificial Intelligence ",
        quantity=5
    )

    assert book.validate() == []


def test_large_quantity():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=100000
    )

    assert book.validate() == []
    assert book.is_available()


def test_zero_quantity_is_not_available():
    book = Book(
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=0
    )

    assert book.validate() == []
    assert book.is_available() is False


def test_book_not_found():
    repo = BookRepositoryImpl()

    repo.connection = MagicMock()

    cursor = MagicMock()

    repo.connection.cursor.return_value = cursor

    cursor.fetchone.return_value = None

    book = repo.get_book_by_id(999)

    assert book is None


def test_book_by_isbn_not_found():
    repo = BookRepositoryImpl()

    repo.connection = MagicMock()

    cursor = MagicMock()

    repo.connection.cursor.return_value = cursor

    cursor.fetchone.return_value = None

    book = repo.get_book_by_isbn("9999999999999")

    assert book is None


def test_get_all_books():
    repo = BookRepositoryImpl()

    repo.connection = MagicMock()

    cursor = MagicMock()

    repo.connection.cursor.return_value = cursor

    cursor.fetchall.return_value = [
        (
            1,
            "Python",
            "Robert Martin",
            "9780132350884",
            "Programming",
            5
        ),
        (
            2,
            "Java",
            "James Gosling",
            "1234567890123",
            "Programming",
            10
        )
    ]

    books = repo.get_all_books()

    assert len(books) == 2

    assert books[0].title == "Python"

    assert books[1].title == "Java"


def test_search_books():
    repo = BookRepositoryImpl()

    repo.connection = MagicMock()

    cursor = MagicMock()

    repo.connection.cursor.return_value = cursor

    cursor.fetchall.return_value = [
        (
            1,
            "Python",
            "Robert Martin",
            "9780132350884",
            "Programming",
            5
        )
    ]

    books = repo.search_books("Python")

    assert len(books) == 1

    assert books[0].title == "Python"


def test_add_book_database_exception(valid_book):
    repo = BookRepositoryImpl()

    repo.connection = MagicMock()

    cursor = MagicMock()

    repo.connection.cursor.return_value = cursor

    cursor.execute.side_effect = Exception("Database Error")

    with pytest.raises(Exception):
        repo.add_book(valid_book)

    repo.connection.rollback.assert_called_once()


def test_update_book_database_exception():
    repo = BookRepositoryImpl()

    repo.connection = MagicMock()

    cursor = MagicMock()

    repo.connection.cursor.return_value = cursor

    cursor.execute.side_effect = Exception("Database Error")

    book = Book(
        book_id=1,
        title="Python",
        author="Robert Martin",
        isbn="9780132350884",
        category="Programming",
        quantity=5
    )

    with pytest.raises(Exception):
        repo.update_book(book)

    repo.connection.rollback.assert_called_once()


def test_delete_book_database_exception():
    repo = BookRepositoryImpl()

    repo.connection = MagicMock()

    cursor = MagicMock()

    repo.connection.cursor.return_value = cursor

    cursor.execute.side_effect = Exception("Database Error")

    with pytest.raises(Exception):
        repo.delete_book(1)

    repo.connection.rollback.assert_called_once()


def test_multiple_validation_messages():
    book = Book(
        title="",
        author="",
        isbn="abc",
        category="",
        quantity="abc"
    )

    errors = book.validate()

    assert "Book title cannot be empty" in errors
    assert "Author name cannot be empty" in errors
    assert "ISBN can contain only digits and hyphens." in errors
    assert "Category cannot be empty" in errors
    assert "Quantity must be an integer" in errors