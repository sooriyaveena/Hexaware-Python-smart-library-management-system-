from dao.fine_repository import FineRepository
from exception.invalid_fine_exception import InvalidFineException
from model.fine import Fine
from util.db_connection import DBConnection
from util.logger_config import get_logger

logger = get_logger(__name__)

class FineRepositoryImpl(FineRepository):
    def __init__(self):
        self.connection = DBConnection.get_connection()

    def get_issue_record(self, issue_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT due_date, return_date, member_id FROM IssueRecords WHERE issue_id = %s"
            cursor.execute(query, (issue_id,))
            record = cursor.fetchone()
            cursor.fetchall()    
            return record
        finally:
            cursor.close()

    def fine_exists(self, issue_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT fine_id FROM Fines WHERE issue_id = %s LIMIT 1"
            cursor.execute(query, (issue_id,))
            result = cursor.fetchone()
            cursor.fetchall()      
            return result is not None
        finally:
            cursor.close()

    def create_fine(self, issue_id, member_id, amount):
        cursor = self.connection.cursor()
        try:
            query = " INSERT INTO Fines (issue_id, member_id, amount, is_paid) VALUES (%s,%s,%s,0)"
            cursor.execute(query,(issue_id, member_id, amount))
            self.connection.commit()
            logger.info( f"Fine Created - Issue ID {issue_id}")
        except Exception as e:
            self.connection.rollback()
            logger.error(e)
            raise
        finally:
            cursor.close()

    def pay_fine(self, fine_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT is_paid FROM Fines WHERE fine_id = %s"
            cursor.execute(query, (fine_id,))
            row = cursor.fetchone()
            if row is None:
                raise InvalidFineException(f"Fine ID {fine_id} not found.")
            is_paid = bool(row[0])
            if is_paid:
                raise InvalidFineException("Fine has already been paid.")
            query = "UPDATE Fines SET is_paid = 1 WHERE fine_id = %s"
            cursor.execute(query, (fine_id,))
            self.connection.commit()
            logger.info(f"Fine Paid {fine_id}")
        except Exception as e:
            self.connection.rollback()
            logger.error(e)
            raise
        finally:
            cursor.close()

    def get_fine_by_member(self, member_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT fine_id, issue_id, member_id, amount, is_paid FROM Fines WHERE member_id=%s"
            cursor.execute(query, (member_id,))
            rows = cursor.fetchall()
            fines = []
            for row in rows:
                fines.append(
                    Fine(
                        fine_id=row[0],
                        issue_id=row[1],
                        member_id=row[2],
                        amount=float(row[3]),
                        is_paid=bool(row[4])
                    ))
            return fines
        finally:
            cursor.close()