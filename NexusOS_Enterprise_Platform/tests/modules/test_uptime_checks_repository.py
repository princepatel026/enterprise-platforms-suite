"""SQLite repository integration tests for Uptime Monitor."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.uptime_checks import UptimeCheck
from app.infrastructure.repositories.uptime_checks import SQLiteUptimeCheckRepository


def _make_repo(tmp_path) -> SQLiteUptimeCheckRepository:
    return SQLiteUptimeCheckRepository(DatabaseManager(tmp_path / "uptime_checks.db"))


def test_uptime_checks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(UptimeCheck(**{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Primary API Gateway'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_uptime_checks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([UptimeCheck(**{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'}), UptimeCheck(**{'name': 'Docs Static Site', 'category': 'web', 'status': 'up', 'latency_ms': 19, 'checks_passed': 1440, 'sla_ms': 300, 'priority': 3, 'notes': 'CDN edge'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='up')
    assert len(filtered) >= 1
    searched = repo.list_items(search='prima')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
