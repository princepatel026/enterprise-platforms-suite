"""Application service tests for Refunds."""
from __future__ import annotations

import pytest

from app.application.schemas.refunds import (
    RefundRequestBulkCreate,
    RefundRequestCreate,
    RefundRequestUpdate,
)
from app.application.services.refunds import RefundRequestService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.refunds import SQLiteRefundRequestRepository


def _make_service(tmp_path) -> tuple[RefundRequestService, EventBus]:
    repo = SQLiteRefundRequestRepository(DatabaseManager(tmp_path / "refunds_svc.db"))
    bus = EventBus()
    return RefundRequestService(repo=repo, event_bus=bus), bus


def test_refunds_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(RefundRequestCreate(**{'name': 'Refunds Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Refunds.'}))
    assert created.id is not None
    updated = svc.update(created.id, RefundRequestUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_refunds_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(RefundRequestCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        RefundRequestBulkCreate(items=[RefundRequestCreate(**{'name': 'Refunds Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Refunds.'}), RefundRequestCreate(**{'name': 'Refunds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Refunds.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
