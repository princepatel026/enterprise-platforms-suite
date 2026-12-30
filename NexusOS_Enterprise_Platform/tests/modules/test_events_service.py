"""Application service tests for Event RSVP Manager."""
from __future__ import annotations

import pytest

from app.application.schemas.events import (
    EventRecordBulkCreate,
    EventRecordCreate,
    EventRecordUpdate,
)
from app.application.services.events import EventRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.events import SQLiteEventRecordRepository


def _make_service(tmp_path) -> tuple[EventRecordService, EventBus]:
    repo = SQLiteEventRecordRepository(DatabaseManager(tmp_path / "events_svc.db"))
    bus = EventBus()
    return EventRecordService(repo=repo, event_bus=bus), bus


def test_events_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(EventRecordCreate(**{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'}))
    assert created.id is not None
    updated = svc.update(created.id, EventRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.rsvp_count == created.rsvp_count + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_events_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(EventRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        EventRecordBulkCreate(items=[EventRecordCreate(**{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'}), EventRecordCreate(**{'name': 'API Security Workshop', 'category': 'training', 'status': 'full', 'rsvp_count': 30, 'waitlist_count': 6, 'capacity': 30, 'priority': 2, 'notes': 'Hands-on lab'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
