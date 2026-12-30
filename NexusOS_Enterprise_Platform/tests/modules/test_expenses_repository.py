"""SQLite repository integration tests for Expense Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.expenses import Expense
from app.infrastructure.repositories.expenses import SQLiteExpenseRepository


def _make_repo(tmp_path) -> SQLiteExpenseRepository:
    return SQLiteExpenseRepository(DatabaseManager(tmp_path / "expenses.db"))


def test_expenses_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Expense(**{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Cloud Hosting Invoice'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_expenses_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Expense(**{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'}), Expense(**{'name': 'Office Supplies', 'category': 'operations', 'status': 'pending', 'amount_cents': 2350, 'tax_percent': 10, 'budget_cents': 10000, 'priority': 4, 'notes': 'Notebooks and pens'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='approved')
    assert len(filtered) >= 1
    searched = repo.list_items(search='cloud')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
