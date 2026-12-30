"""SQLite repository integration tests for Message Queues."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.queues import MessageQueue
from app.infrastructure.repositories.queues import SQLiteMessageQueueRepository


def _make_repo(tmp_path) -> SQLiteMessageQueueRepository:
    return SQLiteMessageQueueRepository(DatabaseManager(tmp_path / "queues.db"))


def test_queues_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(MessageQueue(**{'name': 'Message Queues Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Message Queues.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Message Queues Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_queues_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([MessageQueue(**{'name': 'Message Queues Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Message Queues.'}), MessageQueue(**{'name': 'Message Queues Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Message Queues.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='messa')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
