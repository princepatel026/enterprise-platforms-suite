"""Application service tests for Grocery List."""
from __future__ import annotations

import pytest

from app.application.schemas.groceries import (
    GroceryItemBulkCreate,
    GroceryItemCreate,
    GroceryItemUpdate,
)
from app.application.services.groceries import GroceryItemService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.groceries import SQLiteGroceryItemRepository


def _make_service(tmp_path) -> tuple[GroceryItemService, EventBus]:
    repo = SQLiteGroceryItemRepository(DatabaseManager(tmp_path / "groceries_svc.db"))
    bus = EventBus()
    return GroceryItemService(repo=repo, event_bus=bus), bus


def test_groceries_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(GroceryItemCreate(**{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'}))
    assert created.id is not None
    updated = svc.update(created.id, GroceryItemUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.quantity == created.quantity + 5
    svc.transition_status(created.id, 'skipped')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_groceries_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(GroceryItemCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        GroceryItemBulkCreate(items=[GroceryItemCreate(**{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'}), GroceryItemCreate(**{'name': 'Olive Oil', 'category': 'cooking', 'status': 'bought', 'quantity': 1, 'est_cost_cents': 1200, 'target_quantity': 1, 'priority': 3, 'notes': 'Extra virgin'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
