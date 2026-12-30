"""SQLite repository integration tests for Log Sources."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.log_sources import LogSource
from app.infrastructure.repositories.log_sources import SQLiteLogSourceRepository


def _make_repo(tmp_path) -> SQLiteLogSourceRepository:
    return SQLiteLogSourceRepository(DatabaseManager(tmp_path / "log_sources.db"))


def test_log_sources_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(LogSource(**{'name': 'Log Sources Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Log Sources.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Log Sources Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_log_sources_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([LogSource(**{'name': 'Log Sources Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Log Sources.'}), LogSource(**{'name': 'Log Sources Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Log Sources.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='log s')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
