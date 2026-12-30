"""SQLite repository integration tests for Incident Response Log."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.incidents import IncidentRecord
from app.infrastructure.repositories.incidents import SQLiteIncidentRecordRepository


def _make_repo(tmp_path) -> SQLiteIncidentRecordRepository:
    return SQLiteIncidentRecordRepository(DatabaseManager(tmp_path / "incidents.db"))


def test_incidents_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(IncidentRecord(**{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'High Read Latency Spike'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_incidents_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([IncidentRecord(**{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'}), IncidentRecord(**{'name': 'Webhook Retry Backlog', 'category': 'integrations', 'status': 'mitigated', 'mttr_minutes': 41, 'affected_users': 3, 'sla_minutes': 90, 'priority': 2, 'notes': 'Drained queue'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='resolved')
    assert len(filtered) >= 1
    searched = repo.list_items(search='high ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
