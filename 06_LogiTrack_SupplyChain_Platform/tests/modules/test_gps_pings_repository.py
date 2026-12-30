"""SQLite repository integration tests for GPS Pings."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.gps_pings import GpsCheckpoint
from app.infrastructure.repositories.gps_pings import SQLiteGpsCheckpointRepository


def _make_repo(tmp_path) -> SQLiteGpsCheckpointRepository:
    return SQLiteGpsCheckpointRepository(DatabaseManager(tmp_path / "gps_pings.db"))


def test_gps_pings_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(GpsCheckpoint(**{'name': 'GPS Pings Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for GPS Pings.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'GPS Pings Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_gps_pings_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([GpsCheckpoint(**{'name': 'GPS Pings Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for GPS Pings.'}), GpsCheckpoint(**{'name': 'GPS Pings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for GPS Pings.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='gps p')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
