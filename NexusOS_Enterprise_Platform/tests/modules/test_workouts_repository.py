"""SQLite repository integration tests for Workout Logger."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.workouts import WorkoutLog
from app.infrastructure.repositories.workouts import SQLiteWorkoutLogRepository


def _make_repo(tmp_path) -> SQLiteWorkoutLogRepository:
    return SQLiteWorkoutLogRepository(DatabaseManager(tmp_path / "workouts.db"))


def test_workouts_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(WorkoutLog(**{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Upper Body Strength'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_workouts_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([WorkoutLog(**{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'}), WorkoutLog(**{'name': 'Zone 2 Cardio', 'category': 'cardio', 'status': 'pr_day', 'volume_kg': 600, 'sets_completed': 1, 'target_volume_kg': 500, 'priority': 3, 'notes': '45m steady pace'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='completed')
    assert len(filtered) >= 1
    searched = repo.list_items(search='upper')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
