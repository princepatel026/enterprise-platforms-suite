"""SQLite repository integration tests for Deployments."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.deployments import DeployRun
from app.infrastructure.repositories.deployments import SQLiteDeployRunRepository


def _make_repo(tmp_path) -> SQLiteDeployRunRepository:
    return SQLiteDeployRunRepository(DatabaseManager(tmp_path / "deployments.db"))


def test_deployments_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(DeployRun(**{'name': 'Deployments Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Deployments.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Deployments Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_deployments_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([DeployRun(**{'name': 'Deployments Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Deployments.'}), DeployRun(**{'name': 'Deployments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Deployments.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='deplo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
