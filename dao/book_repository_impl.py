from dao.book_repository import BookRepository
from model.book import Book
from util.db_connection import DBConnection
from util.logger_config import get_logger

logger = get_logger(__name__)

class BookRepositoryImpl(BookRepository):

    def __init__(self):
        self.connection = DBConnection.get_connection()

    def _map_book(self, row):
        "Convert a database row into a Book object."
        return Book(
            book_id=row[0],
            title=row[1],
            author=row[2],
            isbn=row[3],
            category=row[4],
            quantity=row[5]
        )
    
    def add_book(self, book):
        cursor = self.connection.cursor()
        try:
            query = " INSERT INTO Books(title, author, isbn, category, quantity)  VALUES (%s, %s, %s, %s, %s)"
            values = (book.title,book.author,book.isbn,book.category,book.quantity)
            cursor.execute(query, values)
            self.connection.commit()
            logger.info(f"Book Added | Title={book.title} | ISBN={book.isbn}")
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Add Book Error : {e}")
            raise
        finally:
            cursor.close()

    def update_book(self, book):
        cursor = self.connection.cursor()
        try:
            query = "UPDATE Books SET title=%s, author=%s, isbn=%s, category=%s,quantity=%s WHERE book_id=%s"
            values = (book.title, book.author, book.isbn,book.category, book.quantity,book.book_id)
            cursor.execute(query, values)
            self.connection.commit()
            logger.info(f"Book Updated | ID={book.book_id}")
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Update Book Error : {e}")
            raise
        finally:
            cursor.close()

    def delete_book(self, book_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM Books WHERE book_id=%s"
            cursor.execute(query, (book_id,))
            self.connection.commit()
            logger.info(f"Book Deleted | ID={book_id}")
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Delete Book Error : {e}")
            raise
        finally:
            cursor.close()

    def get_book_by_id(self, book_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT book_id, title, author, isbn, category, quantity FROM Books WHERE book_id=%s"
            cursor.execute(query, (book_id,))
            row = cursor.fetchone()
            if row:
                return self._map_book(row)
            return None
        except Exception as e:
            logger.error(f"Get Book Error : {e}")
            raise
        finally:
            cursor.close()

    def get_book_by_isbn(self, isbn):
        cursor = self.connection.cursor()
        try:
            query = "SELECT book_id, title, author, isbn, category, quantity FROM Books WHERE isbn=%s"
            cursor.execute(query, (isbn,))
            row = cursor.fetchone()
            if row:
                return self._map_book(row)
            return None
        except Exception as e:
            logger.error(f"Get Book By ISBN Error : {e}")
            raise
        finally:
            cursor.close()

    def get_all_books(self):
        cursor = self.connection.cursor()
        try:
            query = "SELECT book_id, title, author, isbn, category, quantity FROM Books ORDER BY title"
            cursor.execute(query)
            rows = cursor.fetchall()
            return [self._map_book(row) for row in rows]
        except Exception as e:
            logger.error(f"Get All Books Error : {e}")
            raise
        finally:
            cursor.close()

    def search_books(self, keyword):
        cursor = self.connection.cursor()
        try:
            search_keyword = f"%{keyword}%"
            query = "SELECT book_id,title,author,isbn,category,quantity FROM Books WHERE title LIKE %s OR author LIKE %s  OR isbn LIKE %s OR category LIKE %s  ORDER BY title"
            cursor.execute(
                query,(search_keyword,search_keyword,search_keyword,search_keyword))
            rows = cursor.fetchall()
            return [self._map_book(row) for row in rows]
        except Exception as e:
            logger.error(f"Search Book Error : {e}")
            raise
        finally:
            cursor.close()