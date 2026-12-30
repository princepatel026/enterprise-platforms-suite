"""SQLite repository integration tests for Flashcard Decks."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.flashcards import FlashcardDeck
from app.infrastructure.repositories.flashcards import SQLiteFlashcardDeckRepository


def _make_repo(tmp_path) -> SQLiteFlashcardDeckRepository:
    return SQLiteFlashcardDeckRepository(DatabaseManager(tmp_path / "flashcards.db"))


def test_flashcards_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(FlashcardDeck(**{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Python Internals Deck'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_flashcards_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([FlashcardDeck(**{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'}), FlashcardDeck(**{'name': 'HTTP Status Codes', 'category': 'web', 'status': 'mastered', 'cards_mastered': 25, 'reviews_done': 60, 'cards_total': 25, 'priority': 3, 'notes': 'Quick recall'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='studying')
    assert len(filtered) >= 1
    searched = repo.list_items(search='pytho')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
