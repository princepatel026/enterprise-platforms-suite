"""Application service tests for Vendor Bills."""
from __future__ import annotations

import pytest

from app.application.schemas.bills import (
    VendorBillBulkCreate,
    VendorBillCreate,
    VendorBillUpdate,
)
from app.application.services.bills import VendorBillService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.bills import SQLiteVendorBillRepository


def _make_service(tmp_path) -> tuple[VendorBillService, EventBus]:
    repo = SQLiteVendorBillRepository(DatabaseManager(tmp_path / "bills_svc.db"))
    bus = EventBus()
    return VendorBillService(repo=repo, event_bus=bus), bus


def test_bills_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(VendorBillCreate(**{'name': 'Vendor Bills Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Vendor Bills.'}))
    assert created.id is not None
    updated = svc.update(created.id, VendorBillUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_bills_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(VendorBillCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        VendorBillBulkCreate(items=[VendorBillCreate(**{'name': 'Vendor Bills Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Vendor Bills.'}), VendorBillCreate(**{'name': 'Vendor Bills Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Vendor Bills.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
