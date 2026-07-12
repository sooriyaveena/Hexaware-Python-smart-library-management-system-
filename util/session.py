from util.logger_config import get_logger

logger = get_logger(__name__)

class Session:
    _current_user = None
    _current_role = None
    _current_token = None

    @classmethod
    def login(cls, username, role, token):
        cls._current_user = username
        cls._current_role = role
        cls._current_token = token
        logger.info(f"Session started for {username} ({role})")

    @classmethod
    def logout(cls):
        logger.info(f"Session ended for {cls._current_user}")
        cls._current_user = None
        cls._current_role = None
        cls._current_token = None

    @classmethod
    def get_username(cls):
        return cls._current_user

    @classmethod
    def get_role(cls):
        return cls._current_role

    @classmethod
    def get_token(cls):
        return cls._current_token

    @classmethod
    def is_logged_in(cls):
        return cls._current_token is not None