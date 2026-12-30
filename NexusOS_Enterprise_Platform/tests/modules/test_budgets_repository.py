"""SQLite repository integration tests for Budget Planner."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.budgets import BudgetPlan
from app.infrastructure.repositories.budgets import SQLiteBudgetPlanRepository


def _make_repo(tmp_path) -> SQLiteBudgetPlanRepository:
    return SQLiteBudgetPlanRepository(DatabaseManager(tmp_path / "budgets.db"))


def test_budgets_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(BudgetPlan(**{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Groceries Monthly Budget'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_budgets_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([BudgetPlan(**{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'}), BudgetPlan(**{'name': 'Software Tools Budget', 'category': 'engineering', 'status': 'warning', 'spent_cents': 19000, 'rollover_cents': 0, 'limit_cents': 20000, 'priority': 1, 'notes': 'SaaS renewals'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='groce')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
