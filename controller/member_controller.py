from service.member_service import MemberService
from exception.member_not_found_exception import MemberNotFoundException
from util.decorators import admin_or_librarian_required,member_required
from util.logger_config import get_logger
from view.fine_view import FineView
from view.issue_view import IssueView
from view.member_view import MemberView

logger = get_logger(__name__)

class MemberController:

    def __init__(self):
        self.member_service = MemberService()

    @admin_or_librarian_required
    def add_member(self, user, member):
        try:
            self.member_service.add_member(user, member)
            print("Member Added Successfully")
        except ValueError as validation_error:
            print(validation_error)
        except Exception as member_addition_error:
            logger.error(member_addition_error)
            print(member_addition_error)

    @admin_or_librarian_required
    def get_member_by_id(self, member_id):
        try:
            member = self.member_service.get_member_by_id(member_id)
            return member
        except MemberNotFoundException as member_not_found_error:
            print(member_not_found_error)
            return None
        except Exception as member_fetch_error:
            logger.error(member_fetch_error)
            print(member_fetch_error)
            return None

    @admin_or_librarian_required
    def get_all_members(self):
        try:
            return self.member_service.get_all_members()
        except Exception as member_fetch_error:
            logger.error(member_fetch_error)
            print(member_fetch_error)
            return []

    @admin_or_librarian_required
    def update_member(self, member):
        try:
            self.member_service.update_member(member)
            print("Member Updated Successfully")
        except MemberNotFoundException as member_not_found_error:
            logger.error(member_not_found_error)
            print(member_not_found_error)
        except ValueError as validation_error:
            print(validation_error)
        except Exception as update_error:
            logger.error(update_error)
            print(update_error)

    @admin_or_librarian_required
    def delete_member(self, member_id):
        try:
            self.member_service.delete_member(member_id)
            print("Member Deleted Successfully")
        except MemberNotFoundException as member_not_found_error:
            logger.error(member_not_found_error)
            print(member_not_found_error)
        except Exception as delete_member_error:
            logger.error(delete_member_error)
            print("Cannot delete member because books are issued under this member/member has borrowing history.")

    @member_required
    def view_my_profile(self):
        try:
            member = self.member_service.get_my_profile()
            MemberView.display_member(member)
        except MemberNotFoundException as e:
            print(e)
        except Exception as e:
            print(f"Unexpected error: {e}")

    @member_required
    def view_my_borrowed_books(self):
        try:
            records = self.member_service.get_my_borrowed_books()
            IssueView.display_member_borrowed_books(records)
        except Exception as e:
            print(e)

    @member_required
    def view_my_fine(self):
        try:
            fines = self.member_service.get_my_fine()
            FineView.display_member_fines(fines)
        except Exception as e:
            print(e)