from dao.issue_repository_impl import IssueRepositoryImpl
from dao.book_repository_impl import BookRepositoryImpl
from dao.member_repository_impl import MemberRepositoryImpl
from exception.book_not_found_exception import BookNotFoundException
from exception.member_not_found_exception import MemberNotFoundException
from exception.book_not_available_exception import BookNotAvailableException

from util.logger_config import get_logger

logger = get_logger(__name__)


class IssueService:

    def __init__(self):
        self.issue_repo = IssueRepositoryImpl()
        self.book_repo = BookRepositoryImpl()
        self.member_repo = MemberRepositoryImpl()

    def issue_book(self, member_id, book_id):
        member = self.member_repo.get_member_by_id(member_id)
        if member is None:
            raise MemberNotFoundException(f"Member ID {member_id} not found")
        book = self.book_repo.get_book_by_id(book_id)
        if book is None:
            raise BookNotFoundException(f"Book ID {book_id} not found")
        if book.quantity <= 0:
            raise BookNotAvailableException(f"Book '{book.title}' is currently unavailable")
        self.issue_repo.issue_book(member_id, book_id)
        logger.info(f"Issue Service - Book Issued: {book_id}")

    def return_book(self, issue_id):
        self.issue_repo.return_book(issue_id)
        logger.info(f"Issue Service - Book Returned: {issue_id}")

    def get_all_issued_books(self):
        return self.issue_repo.get_all_issued_books()

    def get_overdue_records(self):
        return self.issue_repo.get_overdue_records()