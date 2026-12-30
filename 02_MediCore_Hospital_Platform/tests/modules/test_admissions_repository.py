"""SQLite repository integration tests for Admissions."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.admissions import AdmissionLog
from app.infrastructure.repositories.admissions import SQLiteAdmissionLogRepository


def _make_repo(tmp_path) -> SQLiteAdmissionLogRepository:
    return SQLiteAdmissionLogRepository(DatabaseManager(tmp_path / "admissions.db"))


def test_admissions_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(AdmissionLog(**{'name': 'Admissions Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Admissions.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Admissions Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_admissions_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([AdmissionLog(**{'name': 'Admissions Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Admissions.'}), AdmissionLog(**{'name': 'Admissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Admissions.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='admis')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
