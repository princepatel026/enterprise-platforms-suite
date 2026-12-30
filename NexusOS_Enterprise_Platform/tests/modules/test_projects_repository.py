"""SQLite repository integration tests for Project Portfolio."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.projects import ProjectRecord
from app.infrastructure.repositories.projects import SQLiteProjectRecordRepository


def _make_repo(tmp_path) -> SQLiteProjectRecordRepository:
    return SQLiteProjectRecordRepository(DatabaseManager(tmp_path / "projects.db"))


def test_projects_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ProjectRecord(**{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'NexusOS Core'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_projects_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ProjectRecord(**{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'}), ProjectRecord(**{'name': 'Mobile Companion', 'category': 'mobile', 'status': 'planning', 'progress_pct': 15, 'team_size': 2, 'target_pct': 100, 'priority': 3, 'notes': 'Discovery phase'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='nexus')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
