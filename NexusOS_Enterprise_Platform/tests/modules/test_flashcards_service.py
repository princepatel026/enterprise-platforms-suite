"""Application service tests for Flashcard Decks."""
from __future__ import annotations

import pytest

from app.application.schemas.flashcards import (
    FlashcardDeckBulkCreate,
    FlashcardDeckCreate,
    FlashcardDeckUpdate,
)
from app.application.services.flashcards import FlashcardDeckService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.flashcards import SQLiteFlashcardDeckRepository


def _make_service(tmp_path) -> tuple[FlashcardDeckService, EventBus]:
    repo = SQLiteFlashcardDeckRepository(DatabaseManager(tmp_path / "flashcards_svc.db"))
    bus = EventBus()
    return FlashcardDeckService(repo=repo, event_bus=bus), bus


def test_flashcards_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FlashcardDeckCreate(**{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'}))
    assert created.id is not None
    updated = svc.update(created.id, FlashcardDeckUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.cards_mastered == created.cards_mastered + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_flashcards_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FlashcardDeckCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FlashcardDeckBulkCreate(items=[FlashcardDeckCreate(**{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'}), FlashcardDeckCreate(**{'name': 'HTTP Status Codes', 'category': 'web', 'status': 'mastered', 'cards_mastered': 25, 'reviews_done': 60, 'cards_total': 25, 'priority': 3, 'notes': 'Quick recall'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
