"""SQLite repository integration tests for CI/CD Pipelines."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.pipelines import CiPipeline
from app.infrastructure.repositories.pipelines import SQLiteCiPipelineRepository


def _make_repo(tmp_path) -> SQLiteCiPipelineRepository:
    return SQLiteCiPipelineRepository(DatabaseManager(tmp_path / "pipelines.db"))


def test_pipelines_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CiPipeline(**{'name': 'CI/CD Pipelines Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for CI/CD Pipelines.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'CI/CD Pipelines Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_pipelines_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CiPipeline(**{'name': 'CI/CD Pipelines Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for CI/CD Pipelines.'}), CiPipeline(**{'name': 'CI/CD Pipelines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for CI/CD Pipelines.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='ci/cd')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
