"""SQLite repository integration tests for Deployment Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.deployments import DeploymentLog
from app.infrastructure.repositories.deployments import SQLiteDeploymentLogRepository


def _make_repo(tmp_path) -> SQLiteDeploymentLogRepository:
    return SQLiteDeploymentLogRepository(DatabaseManager(tmp_path / "deployments.db"))


def test_deployments_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(DeploymentLog(**{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Release v1.0.0 Prod'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_deployments_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([DeploymentLog(**{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'}), DeploymentLog(**{'name': 'Staging Hotfix', 'category': 'staging', 'status': 'queued', 'duration_seconds': 0, 'services_updated': 1, 'target_seconds': 60, 'priority': 2, 'notes': 'Fix CSV header escaping'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='succeeded')
    assert len(filtered) >= 1
    searched = repo.list_items(search='relea')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
