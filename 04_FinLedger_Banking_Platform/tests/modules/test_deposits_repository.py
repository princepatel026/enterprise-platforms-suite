"""SQLite repository integration tests for Term Deposits."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.deposits import TermDeposit
from app.infrastructure.repositories.deposits import SQLiteTermDepositRepository


def _make_repo(tmp_path) -> SQLiteTermDepositRepository:
    return SQLiteTermDepositRepository(DatabaseManager(tmp_path / "deposits.db"))


def test_deposits_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TermDeposit(**{'name': 'Term Deposits Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Term Deposits.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Term Deposits Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_deposits_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TermDeposit(**{'name': 'Term Deposits Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Term Deposits.'}), TermDeposit(**{'name': 'Term Deposits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Term Deposits.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='term ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
