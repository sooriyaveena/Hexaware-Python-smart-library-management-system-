from datetime import datetime

class IssueRecord:

    def __init__(self,issue_id=None,member_id=None,member_name=None,book_id=None,book_title=None,issue_date=None,due_date=None,return_date=None,is_returned=False):
        self.issue_id = issue_id
        self.member_id = member_id
        self.member_name = member_name
        self.book_id = book_id
        self.book_title = book_title
        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date
        self.is_returned = is_returned

    def __str__(self):

        status = "Returned" if self.is_returned else "Issued"

        return (
            f"Issue ID    : {self.issue_id}\n"
            f"Member ID   : {self.member_id}\n"
            f"Book ID     : {self.book_id}\n"
            f"Issue Date  : {self.issue_date}\n"
            f"Due Date    : {self.due_date}\n"
            f"Return Date : {self.return_date if self.return_date else 'Not Returned'}\n"
            f"Status      : {status}"
        )

    def __repr__(self):
        return f"IssueRecord(issue_id={self.issue_id}, member_id={self.member_id}, book_id={self.book_id})"

    def is_overdue(self):
        if self.is_returned:
            return False
        if self.due_date is None:
            return False
        return datetime.now() > self.due_date

    def days_overdue(self):
        if not self.is_overdue():
            return 0
        return (datetime.now() - self.due_date).days

    def calculate_fine(self):
        return self.days_overdue() * 5
    
    def to_dict(self):
        return {
        "issue_id": self.issue_id,
        "member_id": self.member_id,
        "member_name": self.member_name,
        "book_id": self.book_id,
        "book_title": self.book_title,
        "issue_date": self.issue_date,
        "due_date": self.due_date,
        "return_date": self.return_date,
        "is_returned": self.is_returned
    }