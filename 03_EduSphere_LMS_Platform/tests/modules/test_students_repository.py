"""SQLite repository integration tests for Students."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.students import StudentProfile
from app.infrastructure.repositories.students import SQLiteStudentProfileRepository


def _make_repo(tmp_path) -> SQLiteStudentProfileRepository:
    return SQLiteStudentProfileRepository(DatabaseManager(tmp_path / "students.db"))


def test_students_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(StudentProfile(**{'name': 'Students Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Students.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Students Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_students_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([StudentProfile(**{'name': 'Students Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Students.'}), StudentProfile(**{'name': 'Students Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Students.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='stude')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
