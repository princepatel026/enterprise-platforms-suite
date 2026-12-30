"""Application service tests for Pomodoro Focus Sessions."""
from __future__ import annotations

import pytest

from app.application.schemas.pomodoro import (
    FocusSessionBulkCreate,
    FocusSessionCreate,
    FocusSessionUpdate,
)
from app.application.services.pomodoro import FocusSessionService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.pomodoro import SQLiteFocusSessionRepository


def _make_service(tmp_path) -> tuple[FocusSessionService, EventBus]:
    repo = SQLiteFocusSessionRepository(DatabaseManager(tmp_path / "pomodoro_svc.db"))
    bus = EventBus()
    return FocusSessionService(repo=repo, event_bus=bus), bus


def test_pomodoro_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FocusSessionCreate(**{'name': 'API Architecture', 'category': 'deep_work', 'status': 'completed', 'duration_minutes': 25, 'interruptions': 0, 'target_minutes': 25, 'priority': 1, 'notes': 'Designed domain ports'}))
    assert created.id is not None
    updated = svc.update(created.id, FocusSessionUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.duration_minutes == created.duration_minutes + 5
    svc.transition_status(created.id, 'cancelled')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_pomodoro_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FocusSessionCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FocusSessionBulkCreate(items=[FocusSessionCreate(**{'name': 'API Architecture', 'category': 'deep_work', 'status': 'completed', 'duration_minutes': 25, 'interruptions': 0, 'target_minutes': 25, 'priority': 1, 'notes': 'Designed domain ports'}), FocusSessionCreate(**{'name': 'Code Review', 'category': 'review', 'status': 'planned', 'duration_minutes': 15, 'interruptions': 1, 'target_minutes': 20, 'priority': 3, 'notes': 'PR batch #42'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
