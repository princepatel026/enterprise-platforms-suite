"""SQLite repository integration tests for Goal & Milestone Planner."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.goals import Goal
from app.infrastructure.repositories.goals import SQLiteGoalRepository


def _make_repo(tmp_path) -> SQLiteGoalRepository:
    return SQLiteGoalRepository(DatabaseManager(tmp_path / "goals.db"))


def test_goals_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Goal(**{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Launch NexusOS v1'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_goals_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Goal(**{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'}), Goal(**{'name': 'Run Half Marathon', 'category': 'fitness', 'status': 'planned', 'milestones_done': 1, 'confidence_score': 4, 'milestones_total': 6, 'priority': 2, 'notes': '12-week plan'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='in_progress')
    assert len(filtered) >= 1
    searched = repo.list_items(search='launc')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
