"""SQLite repository integration tests for Employees."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.employees import EmployeeRecord
from app.infrastructure.repositories.employees import SQLiteEmployeeRecordRepository


def _make_repo(tmp_path) -> SQLiteEmployeeRecordRepository:
    return SQLiteEmployeeRecordRepository(DatabaseManager(tmp_path / "employees.db"))


def test_employees_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(EmployeeRecord(**{'name': 'Employees Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Employees.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Employees Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_employees_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([EmployeeRecord(**{'name': 'Employees Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Employees.'}), EmployeeRecord(**{'name': 'Employees Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Employees.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='emplo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
