"""SQLite repository integration tests for Vitals Monitor."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.vitals import VitalsLog
from app.infrastructure.repositories.vitals import SQLiteVitalsLogRepository


def _make_repo(tmp_path) -> SQLiteVitalsLogRepository:
    return SQLiteVitalsLogRepository(DatabaseManager(tmp_path / "vitals.db"))


def test_vitals_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(VitalsLog(**{'name': 'Vitals Monitor Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Vitals Monitor.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Vitals Monitor Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_vitals_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([VitalsLog(**{'name': 'Vitals Monitor Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Vitals Monitor.'}), VitalsLog(**{'name': 'Vitals Monitor Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Vitals Monitor.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='vital')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
