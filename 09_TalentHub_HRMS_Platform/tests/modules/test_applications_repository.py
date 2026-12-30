"""SQLite repository integration tests for Applications."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.applications import JobApplication
from app.infrastructure.repositories.applications import SQLiteJobApplicationRepository


def _make_repo(tmp_path) -> SQLiteJobApplicationRepository:
    return SQLiteJobApplicationRepository(DatabaseManager(tmp_path / "applications.db"))


def test_applications_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(JobApplication(**{'name': 'Applications Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Applications.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Applications Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_applications_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([JobApplication(**{'name': 'Applications Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Applications.'}), JobApplication(**{'name': 'Applications Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Applications.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='appli')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
