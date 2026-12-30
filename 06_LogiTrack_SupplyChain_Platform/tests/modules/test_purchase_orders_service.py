"""Application service tests for Purchase Orders."""
from __future__ import annotations

import pytest

from app.application.schemas.purchase_orders import (
    PurchaseOrderBulkCreate,
    PurchaseOrderCreate,
    PurchaseOrderUpdate,
)
from app.application.services.purchase_orders import PurchaseOrderService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.purchase_orders import SQLitePurchaseOrderRepository


def _make_service(tmp_path) -> tuple[PurchaseOrderService, EventBus]:
    repo = SQLitePurchaseOrderRepository(DatabaseManager(tmp_path / "purchase_orders_svc.db"))
    bus = EventBus()
    return PurchaseOrderService(repo=repo, event_bus=bus), bus


def test_purchase_orders_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PurchaseOrderCreate(**{'name': 'Purchase Orders Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Purchase Orders.'}))
    assert created.id is not None
    updated = svc.update(created.id, PurchaseOrderUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_purchase_orders_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PurchaseOrderCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PurchaseOrderBulkCreate(items=[PurchaseOrderCreate(**{'name': 'Purchase Orders Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Purchase Orders.'}), PurchaseOrderCreate(**{'name': 'Purchase Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Purchase Orders.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
