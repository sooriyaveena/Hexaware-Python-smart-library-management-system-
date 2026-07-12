from service.issue_service import IssueService

from exception.book_not_found_exception import BookNotFoundException
from exception.member_not_found_exception import MemberNotFoundException
from exception.book_not_available_exception import BookNotAvailableException
from exception.book_already_returned_exception import BookAlreadyReturnedException

from util.decorators import admin_or_librarian_required
from util.logger_config import get_logger

logger = get_logger(__name__)


class IssueController:

    def __init__(self):
        self.issue_service = IssueService()
    @admin_or_librarian_required
    def issue_book(self, member_id, book_id):
        try:
            self.issue_service.issue_book(member_id, book_id)
            print("Book Issued Successfully")
        except MemberNotFoundException as member_not_found_error:
            logger.error(member_not_found_error.get_error_details())
            print(member_not_found_error)
        except BookNotFoundException as book_not_found_error:
            logger.error(book_not_found_error.get_error_details())
            print(book_not_found_error)
        except BookNotAvailableException as book_not_available_error:
            logger.error(book_not_available_error.get_error_details())
            print(book_not_available_error)

    @admin_or_librarian_required
    def return_book(self, issue_id):
        try:
            self.issue_service.return_book(issue_id)
            print("Book Returned Successfully")
        except BookAlreadyReturnedException as book_returned_error:
            logger.error(book_returned_error.get_error_details())
            print(book_returned_error)
        except Exception as return_book_error:
            logger.error(f"Return Book Error: {return_book_error}")
            print(return_book_error)

    @admin_or_librarian_required
    def get_all_issued_books(self):
        try:
            return self.issue_service.get_all_issued_books()
        except Exception as issued_books_error:
            logger.error(f"Get Issued Books Error: {issued_books_error}")
            print(issued_books_error)
            return []

    @admin_or_librarian_required
    def get_overdue_records(self):
        try:
            return self.issue_service.get_overdue_records()
        except Exception as overdue_records_error:
            logger.error(f"Get Overdue Records Error: {overdue_records_error}")
            print(overdue_records_error)
            return []