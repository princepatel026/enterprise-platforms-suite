"""SQLite repository integration tests for Doctors."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.doctors import DoctorProfile
from app.infrastructure.repositories.doctors import SQLiteDoctorProfileRepository


def _make_repo(tmp_path) -> SQLiteDoctorProfileRepository:
    return SQLiteDoctorProfileRepository(DatabaseManager(tmp_path / "doctors.db"))


def test_doctors_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(DoctorProfile(**{'name': 'Doctors Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Doctors.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Doctors Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_doctors_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([DoctorProfile(**{'name': 'Doctors Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Doctors.'}), DoctorProfile(**{'name': 'Doctors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Doctors.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='docto')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
