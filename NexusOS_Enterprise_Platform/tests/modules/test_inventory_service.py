"""Application service tests for Inventory Registry."""
from __future__ import annotations

import pytest

from app.application.schemas.inventory import (
    InventoryItemBulkCreate,
    InventoryItemCreate,
    InventoryItemUpdate,
)
from app.application.services.inventory import InventoryItemService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.inventory import SQLiteInventoryItemRepository


def _make_service(tmp_path) -> tuple[InventoryItemService, EventBus]:
    repo = SQLiteInventoryItemRepository(DatabaseManager(tmp_path / "inventory_svc.db"))
    bus = EventBus()
    return InventoryItemService(repo=repo, event_bus=bus), bus


def test_inventory_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(InventoryItemCreate(**{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'}))
    assert created.id is not None
    updated = svc.update(created.id, InventoryItemUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.quantity == created.quantity + 5
    svc.transition_status(created.id, 'ordered')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_inventory_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(InventoryItemCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        InventoryItemBulkCreate(items=[InventoryItemCreate(**{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'}), InventoryItemCreate(**{'name': 'Thermal Labels Pack', 'category': 'supplies', 'status': 'low_stock', 'quantity': 3, 'unit_cost_cents': 1200, 'reorder_level': 10, 'priority': 1, 'notes': 'Reorder this week'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
