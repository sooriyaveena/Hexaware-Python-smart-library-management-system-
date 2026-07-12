class IssueView:

    @staticmethod
    def display_issue_menu():
        print("\n===== ISSUE MANAGEMENT =====")
        print("1. Issue Book")
        print("2. Return Book")
        print("3. View Issued Books")
        print("4. View Overdue Records")

    @staticmethod
    def get_issue_details():
        member_id = int( input("Enter Member ID: "))
        book_id = int(input("Enter Book ID: "))
        return member_id, book_id

    @staticmethod
    def get_issue_id():
        return int(input("Enter Issue ID: "))

    @staticmethod
    def display_issue_record(record):
        print("\nIssue Record Details")
        print("-" * 40)
        print(record)

    @staticmethod
    def display_issue_records(records):
        if not records:
            print("No Issue Records Found")
            return
        print("\nIssue Records")
        print("-" * 40)
        for record in records:
            print(record)
            print("-" * 40)

    @staticmethod
    def display_message(message):
        print(message)

    @staticmethod
    def display_member_borrowed_books(records):
        print("\nBorrowed Books")
        print("-" * 60)
        if not records:
            print("No Borrowed Books Found.")
            return
        for record in records:
            print(f"Issue ID    : {record['issue_id']}")
            print(f"Title       : {record['title']}")
            print(f"Author      : {record['author']}")
            print(f"Issue Date  : {record['issue_date']}")
            print(f"Return Date : {record['return_date']}")
            print("-" * 60)