"""Application service tests for Audit Trail."""
from __future__ import annotations

import pytest

from app.application.schemas.audit import (
    AuditEntryBulkCreate,
    AuditEntryCreate,
    AuditEntryUpdate,
)
from app.application.services.audit import AuditEntryService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.audit import SQLiteAuditEntryRepository


def _make_service(tmp_path) -> tuple[AuditEntryService, EventBus]:
    repo = SQLiteAuditEntryRepository(DatabaseManager(tmp_path / "audit_svc.db"))
    bus = EventBus()
    return AuditEntryService(repo=repo, event_bus=bus), bus


def test_audit_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AuditEntryCreate(**{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'}))
    assert created.id is not None
    updated = svc.update(created.id, AuditEntryUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.latency_ms == created.latency_ms + 5
    svc.transition_status(created.id, 'verified')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_audit_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AuditEntryCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AuditEntryBulkCreate(items=[AuditEntryCreate(**{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'}), AuditEntryCreate(**{'name': 'backup.exported', 'category': 'security', 'status': 'info', 'latency_ms': 88, 'actor_id': 1, 'sla_ms': 500, 'priority': 1, 'notes': 'Nightly archive'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
