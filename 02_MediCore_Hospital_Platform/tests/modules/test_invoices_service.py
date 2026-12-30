"""Application service tests for Patient Billing."""
from __future__ import annotations

import pytest

from app.application.schemas.invoices import (
    HospitalInvoiceBulkCreate,
    HospitalInvoiceCreate,
    HospitalInvoiceUpdate,
)
from app.application.services.invoices import HospitalInvoiceService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.invoices import SQLiteHospitalInvoiceRepository


def _make_service(tmp_path) -> tuple[HospitalInvoiceService, EventBus]:
    repo = SQLiteHospitalInvoiceRepository(DatabaseManager(tmp_path / "invoices_svc.db"))
    bus = EventBus()
    return HospitalInvoiceService(repo=repo, event_bus=bus), bus


def test_invoices_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(HospitalInvoiceCreate(**{'name': 'Patient Billing Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Patient Billing.'}))
    assert created.id is not None
    updated = svc.update(created.id, HospitalInvoiceUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_invoices_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(HospitalInvoiceCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        HospitalInvoiceBulkCreate(items=[HospitalInvoiceCreate(**{'name': 'Patient Billing Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Patient Billing.'}), HospitalInvoiceCreate(**{'name': 'Patient Billing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Patient Billing.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
