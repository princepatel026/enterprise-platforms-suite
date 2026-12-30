"""SQLite repository integration tests for Payslips."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.payslips import PayslipRecord
from app.infrastructure.repositories.payslips import SQLitePayslipRecordRepository


def _make_repo(tmp_path) -> SQLitePayslipRecordRepository:
    return SQLitePayslipRecordRepository(DatabaseManager(tmp_path / "payslips.db"))


def test_payslips_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PayslipRecord(**{'name': 'Payslips Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Payslips.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Payslips Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_payslips_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PayslipRecord(**{'name': 'Payslips Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Payslips.'}), PayslipRecord(**{'name': 'Payslips Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Payslips.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='paysl')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
