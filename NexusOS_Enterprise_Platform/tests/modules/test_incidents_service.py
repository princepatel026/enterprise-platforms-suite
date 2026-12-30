"""Application service tests for Incident Response Log."""
from __future__ import annotations

import pytest

from app.application.schemas.incidents import (
    IncidentRecordBulkCreate,
    IncidentRecordCreate,
    IncidentRecordUpdate,
)
from app.application.services.incidents import IncidentRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.incidents import SQLiteIncidentRecordRepository


def _make_service(tmp_path) -> tuple[IncidentRecordService, EventBus]:
    repo = SQLiteIncidentRecordRepository(DatabaseManager(tmp_path / "incidents_svc.db"))
    bus = EventBus()
    return IncidentRecordService(repo=repo, event_bus=bus), bus


def test_incidents_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(IncidentRecordCreate(**{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'}))
    assert created.id is not None
    updated = svc.update(created.id, IncidentRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.mttr_minutes == created.mttr_minutes + 5
    svc.transition_status(created.id, 'postmortem')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_incidents_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(IncidentRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        IncidentRecordBulkCreate(items=[IncidentRecordCreate(**{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'}), IncidentRecordCreate(**{'name': 'Webhook Retry Backlog', 'category': 'integrations', 'status': 'mitigated', 'mttr_minutes': 41, 'affected_users': 3, 'sla_minutes': 90, 'priority': 2, 'notes': 'Drained queue'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
