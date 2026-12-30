"""SQLite repository integration tests for Daily Journal."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.journal import JournalEntry
from app.infrastructure.repositories.journal import SQLiteJournalEntryRepository


def _make_repo(tmp_path) -> SQLiteJournalEntryRepository:
    return SQLiteJournalEntryRepository(DatabaseManager(tmp_path / "journal.db"))


def test_journal_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(JournalEntry(**{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Sprint Kickoff Reflection'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_journal_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([JournalEntry(**{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'}), JournalEntry(**{'name': 'Weekend Notes', 'category': 'personal', 'status': 'draft', 'word_count': 180, 'mood_score': 4, 'target_words': 250, 'priority': 4, 'notes': 'Quiet afternoon'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='published')
    assert len(filtered) >= 1
    searched = repo.list_items(search='sprin')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
