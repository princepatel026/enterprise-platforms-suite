"""Application service tests for Timesheets."""
from __future__ import annotations

import pytest

from app.application.schemas.timesheets import (
    TimesheetLogBulkCreate,
    TimesheetLogCreate,
    TimesheetLogUpdate,
)
from app.application.services.timesheets import TimesheetLogService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.timesheets import SQLiteTimesheetLogRepository


def _make_service(tmp_path) -> tuple[TimesheetLogService, EventBus]:
    repo = SQLiteTimesheetLogRepository(DatabaseManager(tmp_path / "timesheets_svc.db"))
    bus = EventBus()
    return TimesheetLogService(repo=repo, event_bus=bus), bus


def test_timesheets_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(TimesheetLogCreate(**{'name': 'Timesheets Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Timesheets.'}))
    assert created.id is not None
    updated = svc.update(created.id, TimesheetLogUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_timesheets_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(TimesheetLogCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        TimesheetLogBulkCreate(items=[TimesheetLogCreate(**{'name': 'Timesheets Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Timesheets.'}), TimesheetLogCreate(**{'name': 'Timesheets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Timesheets.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
