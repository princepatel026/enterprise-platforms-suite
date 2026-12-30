"""SQLite repository integration tests for Sleep Logger."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.sleep import SleepLog
from app.infrastructure.repositories.sleep import SQLiteSleepLogRepository


def _make_repo(tmp_path) -> SQLiteSleepLogRepository:
    return SQLiteSleepLogRepository(DatabaseManager(tmp_path / "sleep.db"))


def test_sleep_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SleepLog(**{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Monday Night Sleep'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_sleep_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SleepLog(**{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'}), SleepLog(**{'name': 'Short Nap', 'category': 'nap', 'status': 'recovery', 'duration_minutes': 30, 'quality_score': 4, 'target_minutes': 30, 'priority': 3, 'notes': 'Afternoon reset'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='rested')
    assert len(filtered) >= 1
    searched = repo.list_items(search='monda')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
