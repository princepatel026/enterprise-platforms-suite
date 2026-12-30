"""SQLite repository integration tests for Time Blocking Calendar."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.calendar import TimeBlock
from app.infrastructure.repositories.calendar import SQLiteTimeBlockRepository


def _make_repo(tmp_path) -> SQLiteTimeBlockRepository:
    return SQLiteTimeBlockRepository(DatabaseManager(tmp_path / "calendar.db"))


def test_calendar_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TimeBlock(**{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Morning Deep Work'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_calendar_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TimeBlock(**{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'}), TimeBlock(**{'name': 'Team Standup', 'category': 'meeting', 'status': 'scheduled', 'duration_minutes': 30, 'focus_rating': 4, 'planned_minutes': 30, 'priority': 2, 'notes': '11:15-11:45'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='completed')
    assert len(filtered) >= 1
    searched = repo.list_items(search='morni')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
