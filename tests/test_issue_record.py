import pytest
from unittest.mock import MagicMock
from datetime import datetime, timedelta

from model.issue_record import IssueRecord
from dao.issue_repository_impl import IssueRepositoryImpl


def test_overdue_issue_record():
    record = IssueRecord(
        due_date=datetime.now() - timedelta(days=5),
        is_returned=False
    )
    assert record.is_overdue() is True


def test_not_overdue_issue_record():
    record = IssueRecord(
        due_date=datetime.now() + timedelta(days=5),
        is_returned=False
    )
    assert record.is_overdue() is False


def test_issue_book():
    repo = IssueRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    repo.issue_book(1, 1)
    assert cursor.execute.call_count == 2
    repo.connection.commit.assert_called_once()


def test_return_book():
    repo = IssueRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchone.return_value = (1, 0)
    repo.return_book(1)
    assert cursor.execute.call_count == 3
    repo.connection.commit.assert_called_once()


def test_get_all_issued_books():
    repo = IssueRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchall.return_value = [
        (
            1,
            1,
            1,
            datetime.now(),
            datetime.now() + timedelta(days=14),
            None,
            False
        )
    ]
    records = repo.get_all_issued_books()
    assert len(records) == 1
    assert records[0].issue_id == 1
    assert records[0].member_id == 1


def test_get_overdue_records():
    repo = IssueRepositoryImpl()
    repo.get_all_issued_books = MagicMock(
        return_value=[
            IssueRecord(
                issue_id=1,
                member_id=1,
                book_id=1,
                due_date=datetime.now() - timedelta(days=2),
                is_returned=False
            )
        ]
    )
    overdue = repo.get_overdue_records()
    assert len(overdue) == 1
    assert overdue[0].issue_id == 1