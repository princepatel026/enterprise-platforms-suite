"""SQLite repository integration tests for Orders."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.orders import OrderRecord
from app.infrastructure.repositories.orders import SQLiteOrderRecordRepository


def _make_repo(tmp_path) -> SQLiteOrderRecordRepository:
    return SQLiteOrderRecordRepository(DatabaseManager(tmp_path / "orders.db"))


def test_orders_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(OrderRecord(**{'name': 'Orders Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Orders.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Orders Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_orders_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([OrderRecord(**{'name': 'Orders Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Orders.'}), OrderRecord(**{'name': 'Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Orders.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='order')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
