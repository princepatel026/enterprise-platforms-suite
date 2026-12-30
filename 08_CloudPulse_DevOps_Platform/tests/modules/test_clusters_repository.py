"""SQLite repository integration tests for Clusters."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.clusters import K8sCluster
from app.infrastructure.repositories.clusters import SQLiteK8sClusterRepository


def _make_repo(tmp_path) -> SQLiteK8sClusterRepository:
    return SQLiteK8sClusterRepository(DatabaseManager(tmp_path / "clusters.db"))


def test_clusters_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(K8sCluster(**{'name': 'Clusters Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Clusters.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Clusters Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_clusters_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([K8sCluster(**{'name': 'Clusters Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Clusters.'}), K8sCluster(**{'name': 'Clusters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Clusters.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='clust')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
