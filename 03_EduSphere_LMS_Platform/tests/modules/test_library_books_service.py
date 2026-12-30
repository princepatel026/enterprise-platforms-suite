"""Application service tests for Library Books."""
from __future__ import annotations

import pytest

from app.application.schemas.library_books import (
    LibraryBookBulkCreate,
    LibraryBookCreate,
    LibraryBookUpdate,
)
from app.application.services.library_books import LibraryBookService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.library_books import SQLiteLibraryBookRepository


def _make_service(tmp_path) -> tuple[LibraryBookService, EventBus]:
    repo = SQLiteLibraryBookRepository(DatabaseManager(tmp_path / "library_books_svc.db"))
    bus = EventBus()
    return LibraryBookService(repo=repo, event_bus=bus), bus


def test_library_books_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(LibraryBookCreate(**{'name': 'Library Books Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Library Books.'}))
    assert created.id is not None
    updated = svc.update(created.id, LibraryBookUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_library_books_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(LibraryBookCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        LibraryBookBulkCreate(items=[LibraryBookCreate(**{'name': 'Library Books Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Library Books.'}), LibraryBookCreate(**{'name': 'Library Books Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Library Books.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
