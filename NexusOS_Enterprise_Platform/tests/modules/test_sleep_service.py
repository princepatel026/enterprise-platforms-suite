"""Application service tests for Sleep Logger."""
from __future__ import annotations

import pytest

from app.application.schemas.sleep import (
    SleepLogBulkCreate,
    SleepLogCreate,
    SleepLogUpdate,
)
from app.application.services.sleep import SleepLogService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.sleep import SQLiteSleepLogRepository


def _make_service(tmp_path) -> tuple[SleepLogService, EventBus]:
    repo = SQLiteSleepLogRepository(DatabaseManager(tmp_path / "sleep_svc.db"))
    bus = EventBus()
    return SleepLogService(repo=repo, event_bus=bus), bus


def test_sleep_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SleepLogCreate(**{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'}))
    assert created.id is not None
    updated = svc.update(created.id, SleepLogUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.duration_minutes == created.duration_minutes + 5
    svc.transition_status(created.id, 'recovery')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_sleep_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SleepLogCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SleepLogBulkCreate(items=[SleepLogCreate(**{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'}), SleepLogCreate(**{'name': 'Short Nap', 'category': 'nap', 'status': 'recovery', 'duration_minutes': 30, 'quality_score': 4, 'target_minutes': 30, 'priority': 3, 'notes': 'Afternoon reset'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
