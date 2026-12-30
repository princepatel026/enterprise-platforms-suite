"""SQLite repository integration tests for Cache Nodes."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.caches import CacheCluster
from app.infrastructure.repositories.caches import SQLiteCacheClusterRepository


def _make_repo(tmp_path) -> SQLiteCacheClusterRepository:
    return SQLiteCacheClusterRepository(DatabaseManager(tmp_path / "caches.db"))


def test_caches_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CacheCluster(**{'name': 'Cache Nodes Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Cache Nodes.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Cache Nodes Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_caches_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CacheCluster(**{'name': 'Cache Nodes Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Cache Nodes.'}), CacheCluster(**{'name': 'Cache Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Cache Nodes.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='cache')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
