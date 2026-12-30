"""SQLite repository integration tests for City Buses."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.transit_buses import TransitBus
from app.infrastructure.repositories.transit_buses import SQLiteTransitBusRepository


def _make_repo(tmp_path) -> SQLiteTransitBusRepository:
    return SQLiteTransitBusRepository(DatabaseManager(tmp_path / "transit_buses.db"))


def test_transit_buses_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TransitBus(**{'name': 'City Buses Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for City Buses.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'City Buses Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_transit_buses_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TransitBus(**{'name': 'City Buses Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for City Buses.'}), TransitBus(**{'name': 'City Buses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for City Buses.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='city ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
