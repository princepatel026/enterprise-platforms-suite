"""SQLite repository integration tests for Fleet Vehicles."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.vehicles import FleetVehicle
from app.infrastructure.repositories.vehicles import SQLiteFleetVehicleRepository


def _make_repo(tmp_path) -> SQLiteFleetVehicleRepository:
    return SQLiteFleetVehicleRepository(DatabaseManager(tmp_path / "vehicles.db"))


def test_vehicles_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(FleetVehicle(**{'name': 'Fleet Vehicles Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Fleet Vehicles.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Fleet Vehicles Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_vehicles_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([FleetVehicle(**{'name': 'Fleet Vehicles Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Fleet Vehicles.'}), FleetVehicle(**{'name': 'Fleet Vehicles Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Fleet Vehicles.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='fleet')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
