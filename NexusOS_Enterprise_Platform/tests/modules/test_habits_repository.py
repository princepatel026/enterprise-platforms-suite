"""SQLite repository integration tests for Habit Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.habits import Habit
from app.infrastructure.repositories.habits import SQLiteHabitRepository


def _make_repo(tmp_path) -> SQLiteHabitRepository:
    return SQLiteHabitRepository(DatabaseManager(tmp_path / "habits.db"))


def test_habits_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Habit(**{'name': 'Morning Run', 'category': 'health', 'status': 'active', 'streak': 7, 'best_streak': 14, 'target_per_week': 5, 'priority': 2, 'notes': '5km outdoor jog'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Morning Run'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_habits_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Habit(**{'name': 'Morning Run', 'category': 'health', 'status': 'active', 'streak': 7, 'best_streak': 14, 'target_per_week': 5, 'priority': 2, 'notes': '5km outdoor jog'}), Habit(**{'name': 'Read 20 Pages', 'category': 'learning', 'status': 'paused', 'streak': 3, 'best_streak': 9, 'target_per_week': 6, 'priority': 3, 'notes': 'Non-fiction before bed'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='morni')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
