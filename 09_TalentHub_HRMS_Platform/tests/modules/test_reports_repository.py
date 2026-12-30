"""SQLite repository integration tests for HR Reports."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.reports import HrReport
from app.infrastructure.repositories.reports import SQLiteHrReportRepository


def _make_repo(tmp_path) -> SQLiteHrReportRepository:
    return SQLiteHrReportRepository(DatabaseManager(tmp_path / "reports.db"))


def test_reports_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(HrReport(**{'name': 'HR Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for HR Reports.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'HR Reports Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_reports_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([HrReport(**{'name': 'HR Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for HR Reports.'}), HrReport(**{'name': 'HR Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for HR Reports.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='hr re')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
