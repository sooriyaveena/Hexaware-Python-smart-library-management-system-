import pytest
from unittest.mock import MagicMock

from model.user import User
from dao.user_repository_impl import UserRepositoryImpl


@pytest.fixture
def valid_user():
    return User(
        username="test_user",
        password="password123",
        role="admin"
    )


def test_valid_user(valid_user):
    assert valid_user.validate() == []


def test_invalid_user():
    user = User(
        username="a",
        password="123",
        role="manager"
    )
    assert len(user.validate()) > 0


def test_add_user(valid_user):
    repo = UserRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    repo.add_user(valid_user)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()


def test_get_user_by_username():
    repo = UserRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchone.return_value = (
        1,
        "test_user",
        "hashedpassword",
        "admin"
    )
    user = repo.get_user_by_username("test_user")
    assert user is not None
    assert user.username == "test_user"
    assert user.role == "admin"


def test_update_user():
    repo = UserRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    user = User(
        user_id=1,
        username="updated_user",
        password="updated123",
        role="admin"
    )
    repo.update_user(user)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()


def test_delete_user():
    repo = UserRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    repo.delete_user(1)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()