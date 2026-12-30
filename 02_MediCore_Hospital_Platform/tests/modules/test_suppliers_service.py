"""Application service tests for Med Suppliers."""
from __future__ import annotations

import pytest

from app.application.schemas.suppliers import (
    MedSupplierBulkCreate,
    MedSupplierCreate,
    MedSupplierUpdate,
)
from app.application.services.suppliers import MedSupplierService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.suppliers import SQLiteMedSupplierRepository


def _make_service(tmp_path) -> tuple[MedSupplierService, EventBus]:
    repo = SQLiteMedSupplierRepository(DatabaseManager(tmp_path / "suppliers_svc.db"))
    bus = EventBus()
    return MedSupplierService(repo=repo, event_bus=bus), bus


def test_suppliers_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(MedSupplierCreate(**{'name': 'Med Suppliers Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Med Suppliers.'}))
    assert created.id is not None
    updated = svc.update(created.id, MedSupplierUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_suppliers_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(MedSupplierCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        MedSupplierBulkCreate(items=[MedSupplierCreate(**{'name': 'Med Suppliers Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Med Suppliers.'}), MedSupplierCreate(**{'name': 'Med Suppliers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Med Suppliers.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
