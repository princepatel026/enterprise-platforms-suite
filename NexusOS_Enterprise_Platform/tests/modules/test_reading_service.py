"""Application service tests for Reading Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.reading import (
    BookRecordBulkCreate,
    BookRecordCreate,
    BookRecordUpdate,
)
from app.application.services.reading import BookRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.reading import SQLiteBookRecordRepository


def _make_service(tmp_path) -> tuple[BookRecordService, EventBus]:
    repo = SQLiteBookRecordRepository(DatabaseManager(tmp_path / "reading_svc.db"))
    bus = EventBus()
    return BookRecordService(repo=repo, event_bus=bus), bus


def test_reading_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(BookRecordCreate(**{'name': 'Designing Data-Intensive Apps', 'category': 'tech', 'status': 'reading', 'pages_read': 210, 'rating': 5, 'total_pages': 616, 'priority': 1, 'notes': 'Martin Kleppmann'}))
    assert created.id is not None
    updated = svc.update(created.id, BookRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.pages_read == created.pages_read + 5
    svc.transition_status(created.id, 'dropped')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_reading_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(BookRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        BookRecordBulkCreate(items=[BookRecordCreate(**{'name': 'Designing Data-Intensive Apps', 'category': 'tech', 'status': 'reading', 'pages_read': 210, 'rating': 5, 'total_pages': 616, 'priority': 1, 'notes': 'Martin Kleppmann'}), BookRecordCreate(**{'name': 'Deep Work', 'category': 'productivity', 'status': 'finished', 'pages_read': 296, 'rating': 5, 'total_pages': 296, 'priority': 2, 'notes': 'Cal Newport'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
