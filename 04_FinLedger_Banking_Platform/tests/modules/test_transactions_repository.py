"""SQLite repository integration tests for Transactions."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.transactions import LedgerTx
from app.infrastructure.repositories.transactions import SQLiteLedgerTxRepository


def _make_repo(tmp_path) -> SQLiteLedgerTxRepository:
    return SQLiteLedgerTxRepository(DatabaseManager(tmp_path / "transactions.db"))


def test_transactions_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(LedgerTx(**{'name': 'Transactions Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Transactions.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Transactions Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_transactions_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([LedgerTx(**{'name': 'Transactions Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Transactions.'}), LedgerTx(**{'name': 'Transactions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Transactions.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='trans')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
