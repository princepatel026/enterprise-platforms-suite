"""SQLite repository integration tests for Inventory Registry."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.inventory import InventoryItem
from app.infrastructure.repositories.inventory import SQLiteInventoryItemRepository


def _make_repo(tmp_path) -> SQLiteInventoryItemRepository:
    return SQLiteInventoryItemRepository(DatabaseManager(tmp_path / "inventory.db"))


def test_inventory_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(InventoryItem(**{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'USB-C Docking Station'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_inventory_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([InventoryItem(**{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'}), InventoryItem(**{'name': 'Thermal Labels Pack', 'category': 'supplies', 'status': 'low_stock', 'quantity': 3, 'unit_cost_cents': 1200, 'reorder_level': 10, 'priority': 1, 'notes': 'Reorder this week'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='in_stock')
    assert len(filtered) >= 1
    searched = repo.list_items(search='usb-c')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
