"""SQLite repository integration tests for Student Clubs."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.clubs import StudentClub
from app.infrastructure.repositories.clubs import SQLiteStudentClubRepository


def _make_repo(tmp_path) -> SQLiteStudentClubRepository:
    return SQLiteStudentClubRepository(DatabaseManager(tmp_path / "clubs.db"))


def test_clubs_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(StudentClub(**{'name': 'Student Clubs Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Student Clubs.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Student Clubs Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_clubs_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([StudentClub(**{'name': 'Student Clubs Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Student Clubs.'}), StudentClub(**{'name': 'Student Clubs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Student Clubs.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='stude')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
