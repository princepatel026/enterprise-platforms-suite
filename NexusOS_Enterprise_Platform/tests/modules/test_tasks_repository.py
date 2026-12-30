"""SQLite repository integration tests for Kanban Task Board."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.tasks import TaskItem
from app.infrastructure.repositories.tasks import SQLiteTaskItemRepository


def _make_repo(tmp_path) -> SQLiteTaskItemRepository:
    return SQLiteTaskItemRepository(DatabaseManager(tmp_path / "tasks.db"))


def test_tasks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TaskItem(**{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Implement Event Bus'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_tasks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TaskItem(**{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'}), TaskItem(**{'name': 'Add Export Dialog', 'category': 'frontend', 'status': 'in_progress', 'story_points': 3, 'subtasks_done': 1, 'estimate_hours': 4, 'priority': 2, 'notes': 'CSV/JSON button'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='done')
    assert len(filtered) >= 1
    searched = repo.list_items(search='imple')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
