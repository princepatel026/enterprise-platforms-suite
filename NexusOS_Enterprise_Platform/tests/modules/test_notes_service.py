"""Application service tests for Knowledge Notes."""
from __future__ import annotations

import pytest

from app.application.schemas.notes import (
    NoteBulkCreate,
    NoteCreate,
    NoteUpdate,
)
from app.application.services.notes import NoteService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.notes import SQLiteNoteRepository


def _make_service(tmp_path) -> tuple[NoteService, EventBus]:
    repo = SQLiteNoteRepository(DatabaseManager(tmp_path / "notes_svc.db"))
    bus = EventBus()
    return NoteService(repo=repo, event_bus=bus), bus


def test_notes_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(NoteCreate(**{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'}))
    assert created.id is not None
    updated = svc.update(created.id, NoteUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.word_count == created.word_count + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_notes_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(NoteCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        NoteBulkCreate(items=[NoteCreate(**{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'}), NoteCreate(**{'name': 'Meeting Takeaways', 'category': 'team', 'status': 'active', 'word_count': 110, 'revision_count': 1, 'target_words': 100, 'priority': 3, 'notes': 'Weekly sync'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
