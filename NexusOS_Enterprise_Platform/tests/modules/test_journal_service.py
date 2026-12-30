"""Application service tests for Daily Journal."""
from __future__ import annotations

import pytest

from app.application.schemas.journal import (
    JournalEntryBulkCreate,
    JournalEntryCreate,
    JournalEntryUpdate,
)
from app.application.services.journal import JournalEntryService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.journal import SQLiteJournalEntryRepository


def _make_service(tmp_path) -> tuple[JournalEntryService, EventBus]:
    repo = SQLiteJournalEntryRepository(DatabaseManager(tmp_path / "journal_svc.db"))
    bus = EventBus()
    return JournalEntryService(repo=repo, event_bus=bus), bus


def test_journal_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(JournalEntryCreate(**{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'}))
    assert created.id is not None
    updated = svc.update(created.id, JournalEntryUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.word_count == created.word_count + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_journal_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(JournalEntryCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        JournalEntryBulkCreate(items=[JournalEntryCreate(**{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'}), JournalEntryCreate(**{'name': 'Weekend Notes', 'category': 'personal', 'status': 'draft', 'word_count': 180, 'mood_score': 4, 'target_words': 250, 'priority': 4, 'notes': 'Quiet afternoon'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
