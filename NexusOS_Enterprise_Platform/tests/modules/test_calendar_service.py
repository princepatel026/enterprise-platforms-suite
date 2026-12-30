"""Application service tests for Time Blocking Calendar."""
from __future__ import annotations

import pytest

from app.application.schemas.calendar import (
    TimeBlockBulkCreate,
    TimeBlockCreate,
    TimeBlockUpdate,
)
from app.application.services.calendar import TimeBlockService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.calendar import SQLiteTimeBlockRepository


def _make_service(tmp_path) -> tuple[TimeBlockService, EventBus]:
    repo = SQLiteTimeBlockRepository(DatabaseManager(tmp_path / "calendar_svc.db"))
    bus = EventBus()
    return TimeBlockService(repo=repo, event_bus=bus), bus


def test_calendar_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(TimeBlockCreate(**{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'}))
    assert created.id is not None
    updated = svc.update(created.id, TimeBlockUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.duration_minutes == created.duration_minutes + 5
    svc.transition_status(created.id, 'rescheduled')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_calendar_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(TimeBlockCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        TimeBlockBulkCreate(items=[TimeBlockCreate(**{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'}), TimeBlockCreate(**{'name': 'Team Standup', 'category': 'meeting', 'status': 'scheduled', 'duration_minutes': 30, 'focus_rating': 4, 'planned_minutes': 30, 'priority': 2, 'notes': '11:15-11:45'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
