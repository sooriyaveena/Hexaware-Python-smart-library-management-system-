from dao.user_repository_impl import UserRepositoryImpl
from exception.user_not_found_exception import UserNotFoundException
from util.logger_config import get_logger

logger = get_logger(__name__)


class UserService:

    def __init__(self):
        self.user_repo = UserRepositoryImpl()

    def add_user(self, user):
        errors = user.validate()
        if errors:
            raise ValueError("\n".join(errors))
        existing_user = self.user_repo.get_user_by_username(user.username)
        if existing_user is not None:
            raise ValueError("Username already exists.")
        self.user_repo.add_user(user)
        logger.info(f"User Service - User Added: {user.username}")
    
    def get_user_by_id(self, user_id):
        "Retrieve a user by ID."
        user = self.user_repo.get_user_by_id(user_id)
        if user is None:
            raise UserNotFoundException(f"User ID {user_id} not found")
        return user

    def get_user_by_username(self, username):
        " Retrieve a user by username."
        user = self.user_repo.get_user_by_username(username)
        if user is None:
            raise UserNotFoundException(f"Username '{username}' not found")
        return user

    def get_all_users(self):
        "Retrieve all users."
        return self.user_repo.get_all_users()
    
    def update_user(self, user):
        "Validate and update an existing user."
        existing_user = self.user_repo.get_user_by_id(user.user_id)
        if existing_user is None:
            raise UserNotFoundException( f"User ID {user.user_id} not found")
        duplicate_user = self.user_repo.get_user_by_username(user.username)
        if (duplicate_user is not None and duplicate_user.user_id != user.user_id):
            raise ValueError("Username already exists.")
        errors = user.validate()
        if errors:
            raise ValueError("\n".join(errors))
        self.user_repo.update_user(user)
        logger.info(f"User Service - User Updated: {user.user_id}")

    def delete_user(self, user_id):
        "Delete a user by ID."
        existing_user = self.user_repo.get_user_by_id(user_id)
        if existing_user is None:
            raise UserNotFoundException( f"User ID {user_id} not found")
        self.user_repo.delete_user(user_id)
        logger.info(f"User Service - User Deleted: {user_id}")