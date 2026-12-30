"""Application service tests for Pharmacy Stock."""
from __future__ import annotations

import pytest

from app.application.schemas.pharmacy_stock import (
    PharmacyItemBulkCreate,
    PharmacyItemCreate,
    PharmacyItemUpdate,
)
from app.application.services.pharmacy_stock import PharmacyItemService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.pharmacy_stock import SQLitePharmacyItemRepository


def _make_service(tmp_path) -> tuple[PharmacyItemService, EventBus]:
    repo = SQLitePharmacyItemRepository(DatabaseManager(tmp_path / "pharmacy_stock_svc.db"))
    bus = EventBus()
    return PharmacyItemService(repo=repo, event_bus=bus), bus


def test_pharmacy_stock_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PharmacyItemCreate(**{'name': 'Pharmacy Stock Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Pharmacy Stock.'}))
    assert created.id is not None
    updated = svc.update(created.id, PharmacyItemUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_pharmacy_stock_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PharmacyItemCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PharmacyItemBulkCreate(items=[PharmacyItemCreate(**{'name': 'Pharmacy Stock Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Pharmacy Stock.'}), PharmacyItemCreate(**{'name': 'Pharmacy Stock Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Pharmacy Stock.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
