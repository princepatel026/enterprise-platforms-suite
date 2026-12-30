"""SQLite repository integration tests for Smart Parking."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.parking import ParkingLot
from app.infrastructure.repositories.parking import SQLiteParkingLotRepository


def _make_repo(tmp_path) -> SQLiteParkingLotRepository:
    return SQLiteParkingLotRepository(DatabaseManager(tmp_path / "parking.db"))


def test_parking_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ParkingLot(**{'name': 'Smart Parking Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Smart Parking.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Smart Parking Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_parking_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ParkingLot(**{'name': 'Smart Parking Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Smart Parking.'}), ParkingLot(**{'name': 'Smart Parking Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Smart Parking.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='smart')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
