"""SQLite repository integration tests for Reports Engine."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.reports import ReportSpec
from app.infrastructure.repositories.reports import SQLiteReportSpecRepository


def _make_repo(tmp_path) -> SQLiteReportSpecRepository:
    return SQLiteReportSpecRepository(DatabaseManager(tmp_path / "reports.db"))


def test_reports_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ReportSpec(**{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Weekly Productivity Summary'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_reports_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ReportSpec(**{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'}), ReportSpec(**{'name': 'Monthly Burn Report', 'category': 'finance', 'status': 'scheduled', 'rows_generated': 85, 'run_count': 4, 'schedule_days': 30, 'priority': 2, 'notes': 'Expenses + Subscriptions'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='generated')
    assert len(filtered) >= 1
    searched = repo.list_items(search='weekl')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
