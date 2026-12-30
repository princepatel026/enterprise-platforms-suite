"""SQLite repository integration tests for Patients."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.patients import PatientRecord
from app.infrastructure.repositories.patients import SQLitePatientRecordRepository


def _make_repo(tmp_path) -> SQLitePatientRecordRepository:
    return SQLitePatientRecordRepository(DatabaseManager(tmp_path / "patients.db"))


def test_patients_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PatientRecord(**{'name': 'Patients Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Patients.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Patients Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_patients_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PatientRecord(**{'name': 'Patients Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Patients.'}), PatientRecord(**{'name': 'Patients Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Patients.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='patie')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
