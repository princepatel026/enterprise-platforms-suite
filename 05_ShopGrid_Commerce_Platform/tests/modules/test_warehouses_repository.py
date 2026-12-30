"""SQLite repository integration tests for Warehouses."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.warehouses import Warehouse
from app.infrastructure.repositories.warehouses import SQLiteWarehouseRepository


def _make_repo(tmp_path) -> SQLiteWarehouseRepository:
    return SQLiteWarehouseRepository(DatabaseManager(tmp_path / "warehouses.db"))


def test_warehouses_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Warehouse(**{'name': 'Warehouses Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Warehouses.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Warehouses Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_warehouses_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Warehouse(**{'name': 'Warehouses Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Warehouses.'}), Warehouse(**{'name': 'Warehouses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Warehouses.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='wareh')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
