from abc import ABC, abstractmethod

class IssueRepository(ABC):

    @abstractmethod
    def issue_book(self, member_id, book_id):
        pass

    @abstractmethod
    def return_book(self, issue_id):
        pass

    @abstractmethod
    def get_all_issued_books(self):
        pass

    @abstractmethod
    def get_overdue_records(self):
        pass

    @abstractmethod
    def get_books_by_member(self, member_id):
        pass