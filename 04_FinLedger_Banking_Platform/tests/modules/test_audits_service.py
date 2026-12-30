"""Application service tests for Audit Logs."""
from __future__ import annotations

import pytest

from app.application.schemas.audits import (
    FinAuditLogBulkCreate,
    FinAuditLogCreate,
    FinAuditLogUpdate,
)
from app.application.services.audits import FinAuditLogService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.audits import SQLiteFinAuditLogRepository


def _make_service(tmp_path) -> tuple[FinAuditLogService, EventBus]:
    repo = SQLiteFinAuditLogRepository(DatabaseManager(tmp_path / "audits_svc.db"))
    bus = EventBus()
    return FinAuditLogService(repo=repo, event_bus=bus), bus


def test_audits_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FinAuditLogCreate(**{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Audit Logs.'}))
    assert created.id is not None
    updated = svc.update(created.id, FinAuditLogUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_audits_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FinAuditLogCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FinAuditLogBulkCreate(items=[FinAuditLogCreate(**{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Audit Logs.'}), FinAuditLogCreate(**{'name': 'Audit Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Audit Logs.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
