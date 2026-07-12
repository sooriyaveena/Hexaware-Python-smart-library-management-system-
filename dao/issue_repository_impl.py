from dao.issue_repository import IssueRepository
from exception.issue_not_found_exception import IssueNotFoundException
from exception.book_already_returned_exception import BookAlreadyReturnedException
from model.issue_record import IssueRecord
from util.db_connection import DBConnection
from util.logger_config import get_logger

logger = get_logger(__name__)

class IssueRepositoryImpl(IssueRepository):

    def __init__(self):
        self.connection = DBConnection.get_connection()

    def issue_book(self, member_id, book_id):
        cursor = self.connection.cursor()
        try:
            query1 = "INSERT INTO IssueRecords(member_id, book_id, issue_date, due_date, is_returned)VALUES(%s, %s, NOW(), DATE_ADD(NOW(), INTERVAL 14 DAY), 0)"
            cursor.execute(query1, (member_id, book_id))
            query2 = "UPDATE Books SET quantity = quantity - 1 WHERE book_id = %s"
            cursor.execute(query2, (book_id,))
            self.connection.commit()
            logger.info(f"Book Issued - Member ID: {member_id}, Book ID: {book_id}") 
        except Exception as e:
            self.connection.rollback()
            
            raise
        finally:
            cursor.close()

    def return_book(self, issue_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT book_id, is_returned FROM IssueRecords WHERE issue_id = %s"
            cursor.execute(query, (issue_id,))
            row = cursor.fetchone()
            if row is None:
                raise IssueNotFoundException(f"Issue Record ID {issue_id} not found")
            book_id = row[0]
            is_returned = bool(row[1])
            if is_returned:
                raise BookAlreadyReturnedException()
            query1 = "UPDATE IssueRecords SET is_returned = 1, return_date = NOW() WHERE issue_id = %s"
            cursor.execute(query1, (issue_id,))
            query2 = "UPDATE Books SET quantity = quantity + 1 WHERE book_id = %s"
            cursor.execute(query2, (book_id,))
            self.connection.commit()
            logger.info(f"Book Returned - Issue ID: {issue_id}")
        except Exception as e:
            self.connection.rollback()
            raise
        finally:
            cursor.close()

    def get_all_issued_books(self):
        cursor = self.connection.cursor()
        try:
            query = "SELECT issue_id, member_id, book_id, issue_date, due_date, return_date, is_returned FROM IssueRecords"
            cursor.execute(query)
            rows = cursor.fetchall()
            records = []
            for row in rows:
                record = IssueRecord(
                    issue_id=row[0],
                    member_id=row[1],
                    book_id=row[2],
                    issue_date=row[3],
                    due_date=row[4],
                    return_date=row[5],
                    is_returned=bool(row[6])
                )
                records.append(record)
            return records
        except Exception as e:
            logger.error(f"Get Issued Books Error : {e}")
            raise
        finally:
            cursor.close()

    def get_overdue_records(self):
        overdue_records = []
        for record in self.get_all_issued_books():
            if record.is_overdue():
                overdue_records.append(record)
        return overdue_records
    
    def get_books_by_member(self, member_id):
        cursor = self.connection.cursor(dictionary=True)
        try:
            query = """SELECT i.issue_id, b.title, b.author, i.issue_date, i.return_date FROM IssueRecords i INNER JOIN Books b ON i.book_id = b.book_id WHERE i.member_id = %s
                ORDER BY i.issue_date DESC"""
            cursor.execute(query, (member_id,))
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"Get Books By Member Error : {e}")
            raise
        finally:
            cursor.close()