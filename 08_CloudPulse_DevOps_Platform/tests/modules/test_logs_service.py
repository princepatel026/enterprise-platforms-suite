"""Application service tests for Log Streams."""
from __future__ import annotations

import pytest

from app.application.schemas.logs import (
    LogStreamBulkCreate,
    LogStreamCreate,
    LogStreamUpdate,
)
from app.application.services.logs import LogStreamService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.logs import SQLiteLogStreamRepository


def _make_service(tmp_path) -> tuple[LogStreamService, EventBus]:
    repo = SQLiteLogStreamRepository(DatabaseManager(tmp_path / "logs_svc.db"))
    bus = EventBus()
    return LogStreamService(repo=repo, event_bus=bus), bus


def test_logs_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(LogStreamCreate(**{'name': 'Log Streams Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Log Streams.'}))
    assert created.id is not None
    updated = svc.update(created.id, LogStreamUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_logs_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(LogStreamCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        LogStreamBulkCreate(items=[LogStreamCreate(**{'name': 'Log Streams Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Log Streams.'}), LogStreamCreate(**{'name': 'Log Streams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Log Streams.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
