"""SQLite repository integration tests for Hydration Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.hydration import HydrationLog
from app.infrastructure.repositories.hydration import SQLiteHydrationLogRepository


def _make_repo(tmp_path) -> SQLiteHydrationLogRepository:
    return SQLiteHydrationLogRepository(DatabaseManager(tmp_path / "hydration.db"))


def test_hydration_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(HydrationLog(**{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Morning Hydration'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_hydration_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([HydrationLog(**{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'}), HydrationLog(**{'name': 'Post-Workout Bottle', 'category': 'electrolyte', 'status': 'goal_met', 'amount_ml': 750, 'electrolyte_score': 5, 'daily_goal_ml': 2500, 'priority': 1, 'notes': 'After cycling'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='on_track')
    assert len(filtered) >= 1
    searched = repo.list_items(search='morni')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
