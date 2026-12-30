"""SQLite repository integration tests for Order Lines."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.order_items import OrderLine
from app.infrastructure.repositories.order_items import SQLiteOrderLineRepository


def _make_repo(tmp_path) -> SQLiteOrderLineRepository:
    return SQLiteOrderLineRepository(DatabaseManager(tmp_path / "order_items.db"))


def test_order_items_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(OrderLine(**{'name': 'Order Lines Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Order Lines.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Order Lines Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_order_items_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([OrderLine(**{'name': 'Order Lines Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Order Lines.'}), OrderLine(**{'name': 'Order Lines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Order Lines.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='order')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
