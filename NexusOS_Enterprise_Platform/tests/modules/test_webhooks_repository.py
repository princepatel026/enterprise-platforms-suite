"""SQLite repository integration tests for Webhook Manager."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.webhooks import WebhookSub
from app.infrastructure.repositories.webhooks import SQLiteWebhookSubRepository


def _make_repo(tmp_path) -> SQLiteWebhookSubRepository:
    return SQLiteWebhookSubRepository(DatabaseManager(tmp_path / "webhooks.db"))


def test_webhooks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(WebhookSub(**{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Slack Alerts Hook'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_webhooks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([WebhookSub(**{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'}), WebhookSub(**{'name': 'Analytics Sink', 'category': 'metrics', 'status': 'paused', 'deliveries': 45, 'failures': 4, 'max_retries': 3, 'priority': 3, 'notes': 'https://sink.example.com/b'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='slack')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
