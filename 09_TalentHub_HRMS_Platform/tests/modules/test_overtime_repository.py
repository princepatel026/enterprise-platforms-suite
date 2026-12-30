"""SQLite repository integration tests for Overtime Logs."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.overtime import OvertimeLog
from app.infrastructure.repositories.overtime import SQLiteOvertimeLogRepository


def _make_repo(tmp_path) -> SQLiteOvertimeLogRepository:
    return SQLiteOvertimeLogRepository(DatabaseManager(tmp_path / "overtime.db"))


def test_overtime_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(OvertimeLog(**{'name': 'Overtime Logs Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Overtime Logs.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Overtime Logs Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_overtime_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([OvertimeLog(**{'name': 'Overtime Logs Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Overtime Logs.'}), OvertimeLog(**{'name': 'Overtime Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Overtime Logs.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='overt')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
