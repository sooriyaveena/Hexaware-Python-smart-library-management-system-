from service.user_service import UserService
from exception.user_not_found_exception import UserNotFoundException
from util.decorators import admin_required
from util.logger_config import get_logger

logger = get_logger(__name__)


class UserController:

    def __init__(self):
        self.user_service = UserService()

    @admin_required
    def add_user(self, user):
        try:
            self.user_service.add_user(user)
            print("User Added Successfully")
        except ValueError as validation_error:
            print(validation_error)
        except Exception as user_addition_error:
            logger.error(f"User Addition Error: {user_addition_error}")
            print(user_addition_error)

    @admin_required
    def get_user_by_id(self, user_id):
        try:
            return self.user_service.get_user_by_id(user_id)
        except UserNotFoundException as user_not_found_error:
            logger.error(user_not_found_error.get_error_details())
            print(user_not_found_error)
            return None

    @admin_required
    def get_user_by_username(self, username):
        try:
            return self.user_service.get_user_by_username(username)
        except UserNotFoundException as user_not_found_error:
            logger.error(user_not_found_error.get_error_details())
            print(user_not_found_error)
            return None

    @admin_required
    def get_all_users(self):
        try:
            return self.user_service.get_all_users()
        except Exception as users_fetch_error:
            logger.error(f"Get All Users Error: {users_fetch_error}")
            print(users_fetch_error)
            return []

    @admin_required
    def update_user(self, user):
        try:
            self.user_service.update_user(user)
            print("User Updated Successfully")
        except UserNotFoundException as user_not_found_error:
            logger.error(user_not_found_error.get_error_details())
            print(user_not_found_error)
        except ValueError as validation_error:
            print(validation_error)
        except Exception as update_error:
            logger.error(f"User Update Error: {update_error}")
            print(update_error)

    @admin_required
    def delete_user(self, user_id):
        try:
            self.user_service.delete_user(user_id)
            print("User Deleted Successfully")
        except UserNotFoundException as user_not_found_error:
            logger.error(user_not_found_error.get_error_details())
            print(user_not_found_error)
        except Exception as delete_error:
            logger.error(f"User Delete Error: {delete_error}")
            print(delete_error)