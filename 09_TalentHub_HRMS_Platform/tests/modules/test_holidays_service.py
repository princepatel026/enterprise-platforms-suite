"""Application service tests for Holiday Calendar."""
from __future__ import annotations

import pytest

from app.application.schemas.holidays import (
    HolidayEntryBulkCreate,
    HolidayEntryCreate,
    HolidayEntryUpdate,
)
from app.application.services.holidays import HolidayEntryService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.holidays import SQLiteHolidayEntryRepository


def _make_service(tmp_path) -> tuple[HolidayEntryService, EventBus]:
    repo = SQLiteHolidayEntryRepository(DatabaseManager(tmp_path / "holidays_svc.db"))
    bus = EventBus()
    return HolidayEntryService(repo=repo, event_bus=bus), bus


def test_holidays_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(HolidayEntryCreate(**{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'}))
    assert created.id is not None
    updated = svc.update(created.id, HolidayEntryUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_holidays_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(HolidayEntryCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        HolidayEntryBulkCreate(items=[HolidayEntryCreate(**{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'}), HolidayEntryCreate(**{'name': 'Holiday Calendar Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Holiday Calendar.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
