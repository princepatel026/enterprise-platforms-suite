"""SQLite repository integration tests for Operating Rooms."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.operating_rooms import OperatingRoom
from app.infrastructure.repositories.operating_rooms import SQLiteOperatingRoomRepository


def _make_repo(tmp_path) -> SQLiteOperatingRoomRepository:
    return SQLiteOperatingRoomRepository(DatabaseManager(tmp_path / "operating_rooms.db"))


def test_operating_rooms_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(OperatingRoom(**{'name': 'Operating Rooms Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Operating Rooms.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Operating Rooms Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_operating_rooms_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([OperatingRoom(**{'name': 'Operating Rooms Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Operating Rooms.'}), OperatingRoom(**{'name': 'Operating Rooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Operating Rooms.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='opera')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
