"""Application service tests for Payments."""
from __future__ import annotations

import pytest

from app.application.schemas.payments import (
    PaymentEntryBulkCreate,
    PaymentEntryCreate,
    PaymentEntryUpdate,
)
from app.application.services.payments import PaymentEntryService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.payments import SQLitePaymentEntryRepository


def _make_service(tmp_path) -> tuple[PaymentEntryService, EventBus]:
    repo = SQLitePaymentEntryRepository(DatabaseManager(tmp_path / "payments_svc.db"))
    bus = EventBus()
    return PaymentEntryService(repo=repo, event_bus=bus), bus


def test_payments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PaymentEntryCreate(**{'name': 'Payments Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Payments.'}))
    assert created.id is not None
    updated = svc.update(created.id, PaymentEntryUpdate(notes="updated note"))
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
        svc.create(PaymentEntryCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PaymentEntryBulkCreate(items=[PaymentEntryCreate(**{'name': 'Payments Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Payments.'}), PaymentEntryCreate(**{'name': 'Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Payments.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
