from functools import wraps
from util.logger_config import get_logger
from util.session import Session

logger = get_logger(__name__)


def admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not Session.is_logged_in():
            print("Please login first.")
            return
        if Session.get_role() != "admin":
            print("Access Denied! Admin privileges required.")
            logger.warning(
                f"{Session.get_username()} attempted to access "
                f"{func.__name__} without Admin permission.")
            return
        logger.info(f"Admin '{Session.get_username()}' executed {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

def librarian_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not Session.is_logged_in():
            print("Please login first.")
            return
        if Session.get_role() != "librarian":
            print("Access Denied! Librarian privileges required.")
            logger.warning(
                f"{Session.get_username()} attempted to access "
                f"{func.__name__} without Librarian permission.")
            return
        logger.info(f"Librarian '{Session.get_username()}' executed {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

def member_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not Session.is_logged_in():
            print("Please login first.")
            return
        if Session.get_role() != "member":
            print("Access Denied! Member privileges required.")
            logger.warning(
                f"{Session.get_username()} attempted to access "
                f"{func.__name__} without Member permission.")
            return
        logger.info(f"Member '{Session.get_username()}' executed {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


def admin_or_librarian_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not Session.is_logged_in():
            print("Please login first.")
            return
        if Session.get_role() not in ["admin", "librarian"]:
            print("Access Denied!")
            logger.warning(
                f"{Session.get_username()} attempted to access "
                f"{func.__name__} without permission.")
            return
        logger.info( f"{Session.get_role().title()} "f"'{Session.get_username()}' executed {func.__name__}")
        return func(*args, **kwargs)
    return wrapper