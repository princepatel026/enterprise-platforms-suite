"""SQLite repository integration tests for Poll & Voting Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.polls import PollRecord
from app.infrastructure.repositories.polls import SQLitePollRecordRepository


def _make_repo(tmp_path) -> SQLitePollRecordRepository:
    return SQLitePollRecordRepository(DatabaseManager(tmp_path / "polls.db"))


def test_polls_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PollRecord(**{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Sprint Retro Topic Vote'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_polls_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PollRecord(**{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'}), PollRecord(**{'name': 'Office Lunch Choice', 'category': 'social', 'status': 'closed', 'votes_cast': 18, 'options_count': 3, 'target_votes': 15, 'priority': 4, 'notes': 'Winner: Thai'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='open')
    assert len(filtered) >= 1
    searched = repo.list_items(search='sprin')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
