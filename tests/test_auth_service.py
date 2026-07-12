import pytest
import hashlib

from util.auth_service import AuthService
from model.user import User


class MockUserRepository:
    def get_user_by_username(self, username):
        if username == "admin":
            return User(
                user_id=1,
                username="admin",
                password=hashlib.sha256(
                    "admin123".encode()
                ).hexdigest(),
                role="admin"
            )
        return None


@pytest.fixture
def auth_service():
    service = AuthService()
    service.user_repo = MockUserRepository()
    return service


def test_login_success(auth_service):
    result = auth_service.login(
        "admin",
        "admin123"
    )
    assert result is True


def test_login_failure_wrong_username(auth_service):
    result = auth_service.login(
        "invalid_user",
        "admin123"
    )
    assert result is False


def test_login_failure_wrong_password(auth_service):
    result = auth_service.login(
        "admin",
        "wrong_password"
    )
    assert result is False