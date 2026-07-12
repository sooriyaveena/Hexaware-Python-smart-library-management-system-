from datetime import datetime, timedelta

import pytest
from unittest.mock import MagicMock

from model.fine import Fine
from dao.fine_repository_impl import FineRepositoryImpl
from service.fine_service import FineService



@pytest.fixture
def valid_fine():
    return Fine(
        issue_id=1,
        member_id=1,
        amount=100
    )


def test_valid_fine(valid_fine):
    assert valid_fine.validate() == []


def test_invalid_fine():
    fine = Fine( amount=-100)
    assert len(fine.validate()) > 0

def test_calculate_fine():
    service = FineService()
    service.fine_repo = MagicMock()
    due_date = datetime.now() - timedelta(days=10)
    return_date = datetime.now()
    service.fine_repo.get_issue_record.return_value = (
        due_date,
        return_date,
        1
    )
    service.fine_repo.fine_exists.return_value = False
    fine = service.calculate_fine(1)
    assert fine == 50
    service.fine_repo.create_fine.assert_called_once_with(1,1,50)

def test_pay_fine():
    repo = FineRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchone.return_value = (0,)
    repo.pay_fine(1)
    assert cursor.execute.call_count == 2
    repo.connection.commit.assert_called_once()


def test_get_fine_by_member():
    repo = FineRepositoryImpl()
    repo.connection = MagicMock()
    cursor = MagicMock()
    repo.connection.cursor.return_value = cursor
    cursor.fetchall.return_value = [
        (1,1, 1,100,False)]
    fines = repo.get_fine_by_member(1)
    assert len(fines) == 1
    assert fines[0].member_id == 1
    assert fines[0].amount == 100