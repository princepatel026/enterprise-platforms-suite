"""Application service tests for Invoice Management."""
from __future__ import annotations

import pytest

from app.application.schemas.invoices import (
    InvoiceBulkCreate,
    InvoiceCreate,
    InvoiceUpdate,
)
from app.application.services.invoices import InvoiceService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.invoices import SQLiteInvoiceRepository


def _make_service(tmp_path) -> tuple[InvoiceService, EventBus]:
    repo = SQLiteInvoiceRepository(DatabaseManager(tmp_path / "invoices_svc.db"))
    bus = EventBus()
    return InvoiceService(repo=repo, event_bus=bus), bus


def test_invoices_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(InvoiceCreate(**{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'}))
    assert created.id is not None
    updated = svc.update(created.id, InvoiceUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.amount_cents == created.amount_cents + 5
    svc.transition_status(created.id, 'overdue')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_invoices_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(InvoiceCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        InvoiceBulkCreate(items=[InvoiceCreate(**{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'}), InvoiceCreate(**{'name': 'INV-2026-002 Beta Ltd', 'category': 'retainer', 'status': 'paid', 'amount_cents': 85000, 'line_items': 2, 'due_days': 15, 'priority': 2, 'notes': 'Q4 support'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
