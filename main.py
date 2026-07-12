from controller.user_controller import UserController
from controller.book_controller import BookController
from controller.member_controller import MemberController
from controller.issue_controller import IssueController
from controller.fine_controller import FineController
from util.auth_service import AuthService
from view.user_view import UserView
from view.book_view import BookView
from view.member_view import MemberView
from view.issue_view import IssueView
from view.fine_view import FineView
from view.auth_view import AuthView
from model.user import User
from model.book import Book
from model.member import Member
from util.iterators import BookIterator
from util.generators import overdue_books_generator
from util.session import Session


def login():
    auth_service = AuthService()
    while True:
        AuthView.display_login_header()
        username, password = AuthView.get_login_credentials()
        if username is None:
            return None
        if auth_service.login(username, password):
            AuthView.display_login_success(username)
            return auth_service
        AuthView.display_login_failed()

def display_admin_menu():
    print("\n===== ADMIN MENU =====")
    print("1. User Management")
    print("2. Book Management")
    print("3. Member Management")
    print("4. Issue Management")
    print("5. Fine Management")
    print("6. Logout")

def display_librarian_menu():
    print("\n===== LIBRARIAN MENU =====")
    print("1. Book Management")
    print("2. Member Management")
    print("3. Issue Management")
    print("4. Fine Management")
    print("5. Logout")

def display_member_menu():
    print("\n===== MEMBER MENU =====")
    print("1. Search Books")
    print("2. View Available Books")
    print("3. View My Profile")
    print("4. View My Borrowed Books")
    print("5. View My Fine")
    print("6. Logout")

def admin_dashboard(auth_service):
    while True:
        display_admin_menu()
        choice = input("Enter Choice: ")
        if choice == "1":
            user_management()
        elif choice == "2":
            book_management()
        elif choice == "3":
            member_management()
        elif choice == "4":
            issue_management()
        elif choice == "5":
            fine_management()
        elif choice == "6":
            auth_service.logout()
            AuthView.display_logout_message()
            break
        else:
            print("Invalid Choice")


def librarian_dashboard(auth_service):
    while True:
        display_librarian_menu()
        choice = input("Enter Choice: ")
        if choice == "1":
            book_management()
        elif choice == "2":
            member_management()
        elif choice == "3":
            issue_management()
        elif choice == "4":
            fine_management()
        elif choice == "5":
            auth_service.logout()
            break
        else:
            print("Invalid Choice")

def member_dashboard(auth_service):
    while True:
        display_member_menu()
        choice = input("Enter Choice: ")
        if choice == "1":
            keyword = BookView.get_search_keyword()
            books = book_controller.search_books(keyword)
            BookView.display_books(books)
        elif choice == "2":
            books = book_controller.get_all_books()
            BookView.display_books(books)
        elif choice == "3":
            member_controller.view_my_profile()
        elif choice == "4":
            member_controller.view_my_borrowed_books()
        elif choice == "5":
            member_controller.view_my_fine()
        elif choice == "6":
            auth_service.logout()
            AuthView.display_logout_message()
            break
        else:
            print("Invalid Choice")

user_controller = UserController()
book_controller = BookController()
member_controller = MemberController()
issue_controller = IssueController()
fine_controller = FineController()

def user_management():
    while True:
        UserView.display_user_menu()
        print("7. Back")
        user_choice = input("Enter Choice: ")
        if user_choice == "1":
            username, password, role = UserView.get_user_details()
            user = User(
                username=username,
                password=password,
                role=role
            )
            user_controller.add_user(user)
        elif user_choice == "2":
            user_id = UserView.get_user_id()
            user = user_controller.get_user_by_id(user_id)
            if user:
                UserView.display_user(user)
        elif user_choice == "3":
            username = UserView.get_username()
            user = user_controller.get_user_by_username(username)
            if user:
                UserView.display_user(user)
        elif user_choice == "4":
            users = user_controller.get_all_users()
            UserView.display_users(users)
        elif user_choice == "5":
            user_id = UserView.get_user_id()
            existing_user = user_controller.get_user_by_id(user_id)
            if not existing_user:
                print("User Not Found")
                continue
            username, password, role = (
                UserView.get_updated_user_details(
                    existing_user
                )
            )
            updated_user = User(
                user_id=user_id,
                username=username,
                password=password,
                role=role
            )
            user_controller.update_user(updated_user)
        elif user_choice == "6":
            user_id = UserView.get_user_id()
            user_controller.delete_user(user_id)
        elif user_choice == "7":
            break
        else:
            print("Invalid Choice")

def book_management():
    while True:
        BookView.display_book_menu()
        book_choice = input("Enter Choice: ")
        if book_choice == "1":
            title, author, isbn, category, quantity = (BookView.get_book_details())
            book = Book(
                title=title,
                author=author,
                isbn=isbn,
                category=category,
                quantity=quantity
            )
            book_controller.add_book(book)
        elif book_choice == "2":
            books = book_controller.get_all_books()
            iterator = BookIterator(books)
            print("\nBook List")
            print("-" * 40)
            for book in iterator:
                print(book)
        elif book_choice == "3":
            keyword = BookView.get_search_keyword()
            books = book_controller.search_books(keyword)
            BookView.display_books(books)
        elif book_choice == "4":
            book_id = BookView.get_book_id()
            existing_book = book_controller.get_book_by_id(book_id)
            if not existing_book:
                print("Book Not Found")
                continue
            title, author, isbn, category, quantity = (
                BookView.get_updated_book_details(
                    existing_book
                )
            )
            updated_book = Book(
                book_id=existing_book.book_id,
                title=title,
                author=author,
                isbn=isbn,
                category=category,
                quantity=quantity
            )
            book_controller.update_book(updated_book)
        elif book_choice == "5":
            book_id = BookView.get_book_id()
            book_controller.delete_book(book_id)
        elif book_choice == "6":
            break
        else:
            print("Invalid Choice")

def member_management():
    while True:
        MemberView.display_member_menu()
        print("6. Back")
        member_choice = input("Enter Choice: ")
        if member_choice == "1":
            username, password, name, email, phone, address = (MemberView.get_member_details())
            user = User(
                username=username,
                password=password,
                role="member"
            )
            member = Member(
                name=name,
                email=email,
                phone=phone,
                address=address
            )
            member_controller.add_member(user, member)
        elif member_choice == "2":
            member_id = MemberView.get_member_id()
            member = member_controller.get_member_by_id(member_id)
            if member:
                MemberView.display_member(member)
        elif member_choice == "3":
            members = member_controller.get_all_members()
            MemberView.display_members(members)
        elif member_choice == "4":
            member_id = MemberView.get_member_id()
            existing_member = (
                member_controller.get_member_by_id(member_id)
            )
            if not existing_member:
                print("Member Not Found")
                continue
            name, email, phone, address = (
                MemberView.get_updated_member_details(
                    existing_member
                )
            )
            updated_member = Member(
                member_id=existing_member.member_id,
                name=name,
                email=email,
                phone=phone,
                address=address
            )
            member_controller.update_member(updated_member)
        elif member_choice == "5":
            member_id = MemberView.get_member_id()
            member_controller.delete_member(member_id)
        elif member_choice == "6":
            break
        else:
            print("Invalid Choice")

def issue_management():
    while True:
        IssueView.display_issue_menu()
        print("5. Back")
        issue_choice = input("Enter Choice: ")
        if issue_choice == "1":
            member_id, book_id = IssueView.get_issue_details()
            issue_controller.issue_book( member_id,book_id)
        elif issue_choice == "2":
            issue_id = IssueView.get_issue_id()
            issue_controller.return_book(issue_id)
        elif issue_choice == "3":
            records = issue_controller.get_all_issued_books()
            IssueView.display_issue_records(records)
        elif issue_choice == "4":
            records = issue_controller.get_overdue_records()
            print("\nOverdue Records")
            print("-" * 40)
            found = False
            for record in overdue_books_generator(records):
                print(record)
                found = True
                print("-" * 40)
            if not found:
                print("No Overdue Records Found")
        elif issue_choice == "5":
            break
        else:
            print("Invalid Choice")

def fine_management():
    while True:
        FineView.display_fine_menu()
        print("4. Back")
        fine_choice = input("Enter Choice: ")
        if fine_choice == "1":
            issue_id = FineView.get_issue_id()
            fine_controller.calculate_fine(issue_id)
        elif fine_choice == "2":
            fine_id = FineView.get_fine_id()
            fine_controller.pay_fine(fine_id)
        elif fine_choice == "3":
            member_id = FineView.get_member_id()
            fines = fine_controller.get_fine_by_member(member_id)
            print("\nFine Details")
            print("-" * 40)
            if fines:
                for fine in fines:
                    FineView.display_fine(fine)
            else:
                print("No Fine Records Found")
        elif fine_choice == "4":
            break
        else:
            print("Invalid Choice")



def main():
    while True:
        auth_service = login()
        if auth_service is None:
            print("Application Closed")
            break
        role = Session.get_role()
        if role == "admin":
            admin_dashboard(auth_service)
        elif role == "librarian":
            librarian_dashboard(auth_service)
        elif role == "member":
            member_dashboard(auth_service)


if __name__ == "__main__":
    main()