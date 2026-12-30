"""SQLite repository integration tests for Reimbursements."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.reimburse import ExpenseClaim
from app.infrastructure.repositories.reimburse import SQLiteExpenseClaimRepository


def _make_repo(tmp_path) -> SQLiteExpenseClaimRepository:
    return SQLiteExpenseClaimRepository(DatabaseManager(tmp_path / "reimburse.db"))


def test_reimburse_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ExpenseClaim(**{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Reimbursements Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_reimburse_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ExpenseClaim(**{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'}), ExpenseClaim(**{'name': 'Reimbursements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Reimbursements.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='reimb')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
