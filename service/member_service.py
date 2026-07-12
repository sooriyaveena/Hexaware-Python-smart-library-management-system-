from dao.member_repository_impl import MemberRepositoryImpl
from dao.user_repository_impl import UserRepositoryImpl
from dao.issue_repository_impl import IssueRepositoryImpl
from dao.fine_repository_impl import FineRepositoryImpl
from exception.member_not_found_exception import MemberNotFoundException
from model.user import User
from util.logger_config import get_logger
from util.session import Session

logger = get_logger(__name__)


class MemberService:

    def __init__(self):
        self.member_repo = MemberRepositoryImpl()
        self.user_repo = UserRepositoryImpl()
        self.issue_repo = IssueRepositoryImpl()
        self.fine_repo = FineRepositoryImpl()

    def add_member(self, user, member):

        user_errors = user.validate()
        member_errors = member.validate()
        errors = user_errors + member_errors
        if errors:
            raise ValueError("\n".join(errors))
        user.role = "member"
        user = self.user_repo.add_user(user)
        member.user_id = user.user_id
        self.member_repo.add_member(member)
        logger.info(f"Member Service - Member Added: {member.name}")

    def get_member_by_id(self, member_id):
        member = self.member_repo.get_member_by_id(member_id)
        if member is None:
            raise MemberNotFoundException( f"Member ID {member_id} not found")
        return member

    def get_all_members(self):
        return self.member_repo.get_all_members()

    def update_member(self, member):
        existing_member = self.member_repo.get_member_by_id( member.member_id)
        if existing_member is None:
            raise MemberNotFoundException(f"Member ID {member.member_id} not found")
        errors = member.validate()
        if errors:
            raise ValueError("\n".join(errors))
        self.member_repo.update_member(member)
        logger.info(f"Member Service - Member Updated: {member.member_id}")

    def delete_member(self, member_id):
        existing_member = self.member_repo.get_member_by_id(member_id)
        if existing_member is None:
            raise MemberNotFoundException(f"Member ID {member_id} not found")
        self.member_repo.delete_member(member_id)
        logger.info(f"Member Service - Member Deleted: {member_id}")

    def get_my_profile(self):
        username = Session.get_username()
        user = self.user_repo.get_user_by_username(username)
        if user is None:
            raise MemberNotFoundException("User not found.")
        member = self.member_repo.get_member_by_user_id(user.user_id)
        if member is None:
            raise MemberNotFoundException("Member profile not found.")
        return member
    
    def get_my_borrowed_books(self):
        username = Session.get_username()
        user = self.user_repo.get_user_by_username(username)
        if user is None:
            raise MemberNotFoundException("User not found.")
        member = self.member_repo.get_member_by_user_id(user.user_id)
        if member is None:
            raise MemberNotFoundException("Member profile not found.")
        return self.issue_repo.get_books_by_member(member.member_id)

    def get_my_fine(self):
        username = Session.get_username()
        user = self.user_repo.get_user_by_username(username)
        if user is None:
            raise MemberNotFoundException("User not found.")
        member = self.member_repo.get_member_by_user_id(user.user_id)
        if member is None:
            raise MemberNotFoundException("Member profile not found.")
        return self.fine_repo.get_fine_by_member(member.member_id)