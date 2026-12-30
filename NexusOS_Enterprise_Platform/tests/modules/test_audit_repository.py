"""SQLite repository integration tests for Audit Trail."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.audit import AuditEntry
from app.infrastructure.repositories.audit import SQLiteAuditEntryRepository


def _make_repo(tmp_path) -> SQLiteAuditEntryRepository:
    return SQLiteAuditEntryRepository(DatabaseManager(tmp_path / "audit.db"))


def test_audit_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(AuditEntry(**{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'habit.created'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_audit_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([AuditEntry(**{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'}), AuditEntry(**{'name': 'backup.exported', 'category': 'security', 'status': 'info', 'latency_ms': 88, 'actor_id': 1, 'sla_ms': 500, 'priority': 1, 'notes': 'Nightly archive'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='verified')
    assert len(filtered) >= 1
    searched = repo.list_items(search='habit')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
