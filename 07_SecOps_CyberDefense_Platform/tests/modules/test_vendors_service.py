"""Application service tests for Vendor Risk."""
from __future__ import annotations

import pytest

from app.application.schemas.vendors import (
    VendorRiskBulkCreate,
    VendorRiskCreate,
    VendorRiskUpdate,
)
from app.application.services.vendors import VendorRiskService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.vendors import SQLiteVendorRiskRepository


def _make_service(tmp_path) -> tuple[VendorRiskService, EventBus]:
    repo = SQLiteVendorRiskRepository(DatabaseManager(tmp_path / "vendors_svc.db"))
    bus = EventBus()
    return VendorRiskService(repo=repo, event_bus=bus), bus


def test_vendors_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(VendorRiskCreate(**{'name': 'Vendor Risk Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Vendor Risk.'}))
    assert created.id is not None
    updated = svc.update(created.id, VendorRiskUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_vendors_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(VendorRiskCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        VendorRiskBulkCreate(items=[VendorRiskCreate(**{'name': 'Vendor Risk Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Vendor Risk.'}), VendorRiskCreate(**{'name': 'Vendor Risk Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Vendor Risk.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
