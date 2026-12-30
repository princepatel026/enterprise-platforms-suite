"""SQLite repository integration tests for Subscriptions."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.subscriptions import RecurringPlan
from app.infrastructure.repositories.subscriptions import SQLiteRecurringPlanRepository


def _make_repo(tmp_path) -> SQLiteRecurringPlanRepository:
    return SQLiteRecurringPlanRepository(DatabaseManager(tmp_path / "subscriptions.db"))


def test_subscriptions_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RecurringPlan(**{'name': 'Subscriptions Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Subscriptions.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Subscriptions Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_subscriptions_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RecurringPlan(**{'name': 'Subscriptions Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Subscriptions.'}), RecurringPlan(**{'name': 'Subscriptions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Subscriptions.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='subsc')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
