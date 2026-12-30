"""SQLite repository integration tests for Shipments."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.shipments import ShipmentOrder
from app.infrastructure.repositories.shipments import SQLiteShipmentOrderRepository


def _make_repo(tmp_path) -> SQLiteShipmentOrderRepository:
    return SQLiteShipmentOrderRepository(DatabaseManager(tmp_path / "shipments.db"))


def test_shipments_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ShipmentOrder(**{'name': 'Shipments Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Shipments.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Shipments Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_shipments_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ShipmentOrder(**{'name': 'Shipments Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Shipments.'}), ShipmentOrder(**{'name': 'Shipments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Shipments.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='shipm')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
