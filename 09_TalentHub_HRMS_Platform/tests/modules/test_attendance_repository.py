"""SQLite repository integration tests for Attendance."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.attendance import WorkAttendance
from app.infrastructure.repositories.attendance import SQLiteWorkAttendanceRepository


def _make_repo(tmp_path) -> SQLiteWorkAttendanceRepository:
    return SQLiteWorkAttendanceRepository(DatabaseManager(tmp_path / "attendance.db"))


def test_attendance_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(WorkAttendance(**{'name': 'Attendance Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Attendance.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Attendance Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_attendance_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([WorkAttendance(**{'name': 'Attendance Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Attendance.'}), WorkAttendance(**{'name': 'Attendance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Attendance.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='atten')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
