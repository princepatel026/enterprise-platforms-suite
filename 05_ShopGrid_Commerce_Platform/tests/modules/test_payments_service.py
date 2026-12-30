"""Application service tests for Payments."""
from __future__ import annotations

import pytest

from app.application.schemas.payments import (
    OrderPaymentBulkCreate,
    OrderPaymentCreate,
    OrderPaymentUpdate,
)
from app.application.services.payments import OrderPaymentService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.payments import SQLiteOrderPaymentRepository


def _make_service(tmp_path) -> tuple[OrderPaymentService, EventBus]:
    repo = SQLiteOrderPaymentRepository(DatabaseManager(tmp_path / "payments_svc.db"))
    bus = EventBus()
    return OrderPaymentService(repo=repo, event_bus=bus), bus


def test_payments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(OrderPaymentCreate(**{'name': 'Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Payments.'}))
    assert created.id is not None
    updated = svc.update(created.id, OrderPaymentUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_payments_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(OrderPaymentCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        OrderPaymentBulkCreate(items=[OrderPaymentCreate(**{'name': 'Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Payments.'}), OrderPaymentCreate(**{'name': 'Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Payments.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
