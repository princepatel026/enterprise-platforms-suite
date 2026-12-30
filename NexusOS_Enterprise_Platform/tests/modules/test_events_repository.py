"""SQLite repository integration tests for Event RSVP Manager."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.events import EventRecord
from app.infrastructure.repositories.events import SQLiteEventRecordRepository


def _make_repo(tmp_path) -> SQLiteEventRecordRepository:
    return SQLiteEventRecordRepository(DatabaseManager(tmp_path / "events.db"))


def test_events_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(EventRecord(**{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Local Python Meetup'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_events_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([EventRecord(**{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'}), EventRecord(**{'name': 'API Security Workshop', 'category': 'training', 'status': 'full', 'rsvp_count': 30, 'waitlist_count': 6, 'capacity': 30, 'priority': 2, 'notes': 'Hands-on lab'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='open')
    assert len(filtered) >= 1
    searched = repo.list_items(search='local')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
