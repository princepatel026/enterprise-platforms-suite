"""SQLite repository integration tests for Notification Center."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.notifications import Notification
from app.infrastructure.repositories.notifications import SQLiteNotificationRepository


def _make_repo(tmp_path) -> SQLiteNotificationRepository:
    return SQLiteNotificationRepository(DatabaseManager(tmp_path / "notifications.db"))


def test_notifications_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Notification(**{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Daily Backup Completed'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_notifications_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Notification(**{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'}), Notification(**{'name': 'Invoice Due Soon', 'category': 'finance', 'status': 'read', 'severity': 3, 'retry_count': 1, 'ttl_hours': 72, 'priority': 1, 'notes': 'INV-2026-001'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='unread')
    assert len(filtered) >= 1
    searched = repo.list_items(search='daily')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
