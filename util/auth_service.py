import hashlib

from dao.user_repository_impl import UserRepositoryImpl
from util.jwt_util import generate_token, verify_token, decode_token
from util.logger_config import get_logger
from util.session import Session

logger = get_logger(__name__)


class AuthService:

    def __init__(self):
        self.user_repo = UserRepositoryImpl()
        self.token = None

    def login(self, username, password):
        try:

            user = self.user_repo.get_user_by_username(username)

            if user is None:
                logger.warning(
                    f"Login failed - username not found: {username}"
                )
                print("Login Failed: Incorrect username or password")
                return False

            entered_password_hash = hashlib.sha256(
                password.encode()
            ).hexdigest()

            if (
                user.password != password
                and user.password != entered_password_hash
            ):
                logger.warning(
                    f"Login failed - incorrect password for: {username}"
                )
                print("Login Failed: Incorrect username or password")
                return False

            self.token = generate_token(
                user.user_id,
                user.username,
                user.role
            )

        
            Session.login(
                user.username,
                user.role,
                self.token
            )

            logger.info(
                f"Login successful: {username}"
            )

            return True

        except Exception as login_error:
            logger.error(
                f"Login error: {login_error}"
            )
            print(f"Login Error: {login_error}")
            return False

    def logout(self):

        username = Session.get_username()

        Session.logout()

        self.token = None

        logger.info(
            f"User logged out: {username}"
        )

    def is_logged_in(self):

        if self.token is None:
            return False

        return verify_token(self.token)

    def get_current_user(self):

        return Session.get_username()

    def get_current_role(self):

        return Session.get_role()