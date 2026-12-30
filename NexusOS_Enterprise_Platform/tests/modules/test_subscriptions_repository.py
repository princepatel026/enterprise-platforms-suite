"""SQLite repository integration tests for Subscription Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.subscriptions import Subscription
from app.infrastructure.repositories.subscriptions import SQLiteSubscriptionRepository


def _make_repo(tmp_path) -> SQLiteSubscriptionRepository:
    return SQLiteSubscriptionRepository(DatabaseManager(tmp_path / "subscriptions.db"))


def test_subscriptions_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Subscription(**{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'GitHub Pro'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_subscriptions_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Subscription(**{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'}), Subscription(**{'name': 'Design Tool Trial', 'category': 'design', 'status': 'trial', 'monthly_cents': 1200, 'seats': 3, 'renewal_day': 28, 'priority': 3, 'notes': 'Review before renewal'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='githu')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
