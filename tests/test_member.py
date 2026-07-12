import pytest
from unittest.mock import MagicMock

from model.member import Member
from dao.member_repository_impl import MemberRepositoryImpl


@pytest.fixture
def valid_member():
    return Member(
        name="John Doe",
        email="john@example.com",
        phone="9876543210",
        address="Chennai"
    )


def test_valid_member(valid_member):
    assert valid_member.validate() == []


def test_invalid_member():
    member = Member(
        name="1",
        email="abc",
        phone="123"
    )
    assert len(member.validate()) > 0


def test_add_member(valid_member):
    repo = MemberRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    repo.add_member(valid_member)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()


def test_get_member_by_id():
    repo = MemberRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchone.return_value = (
        1,                  
        18,                 
        "John Doe",         
        "john@example.com", 
        "9876543210",       
        "Chennai"           
    )
    member = repo.get_member_by_id(1)
    assert member is not None
    assert member.member_id == 1
    assert member.name == "John Doe"
    assert member.email == "john@example.com"


def test_update_member():
    repo = MemberRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    member = Member(
        member_id=1,
        name="Updated Member",
        email="updated@example.com",
        phone="9999999999",
        address="Bangalore"
    )
    repo.update_member(member)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()


def test_delete_member():
    repo = MemberRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    repo.delete_member(1)
    cursor.execute.assert_called_once()
    repo.connection.commit.assert_called_once()