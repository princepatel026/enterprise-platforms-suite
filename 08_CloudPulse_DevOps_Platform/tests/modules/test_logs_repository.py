"""SQLite repository integration tests for Log Streams."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.logs import LogStream
from app.infrastructure.repositories.logs import SQLiteLogStreamRepository


def _make_repo(tmp_path) -> SQLiteLogStreamRepository:
    return SQLiteLogStreamRepository(DatabaseManager(tmp_path / "logs.db"))


def test_logs_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(LogStream(**{'name': 'Log Streams Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Log Streams.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Log Streams Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_logs_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([LogStream(**{'name': 'Log Streams Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Log Streams.'}), LogStream(**{'name': 'Log Streams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Log Streams.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='log s')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
