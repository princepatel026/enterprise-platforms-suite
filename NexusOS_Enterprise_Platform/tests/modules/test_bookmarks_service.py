"""Application service tests for Bookmark Vault."""
from __future__ import annotations

import pytest

from app.application.schemas.bookmarks import (
    BookmarkBulkCreate,
    BookmarkCreate,
    BookmarkUpdate,
)
from app.application.services.bookmarks import BookmarkService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.bookmarks import SQLiteBookmarkRepository


def _make_service(tmp_path) -> tuple[BookmarkService, EventBus]:
    repo = SQLiteBookmarkRepository(DatabaseManager(tmp_path / "bookmarks_svc.db"))
    bus = EventBus()
    return BookmarkService(repo=repo, event_bus=bus), bus


def test_bookmarks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(BookmarkCreate(**{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'}))
    assert created.id is not None
    updated = svc.update(created.id, BookmarkUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.click_count == created.click_count + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_bookmarks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(BookmarkCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        BookmarkBulkCreate(items=[BookmarkCreate(**{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'}), BookmarkCreate(**{'name': 'SQLite WAL Guide', 'category': 'database', 'status': 'verified', 'click_count': 12, 'quality_rating': 4, 'review_days': 60, 'priority': 3, 'notes': 'https://sqlite.org/wal.html'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
