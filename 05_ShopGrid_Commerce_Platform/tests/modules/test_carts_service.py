"""Application service tests for Carts."""
from __future__ import annotations

import pytest

from app.application.schemas.carts import (
    ShoppingCartBulkCreate,
    ShoppingCartCreate,
    ShoppingCartUpdate,
)
from app.application.services.carts import ShoppingCartService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.carts import SQLiteShoppingCartRepository


def _make_service(tmp_path) -> tuple[ShoppingCartService, EventBus]:
    repo = SQLiteShoppingCartRepository(DatabaseManager(tmp_path / "carts_svc.db"))
    bus = EventBus()
    return ShoppingCartService(repo=repo, event_bus=bus), bus


def test_carts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ShoppingCartCreate(**{'name': 'Carts Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Carts.'}))
    assert created.id is not None
    updated = svc.update(created.id, ShoppingCartUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_carts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ShoppingCartCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ShoppingCartBulkCreate(items=[ShoppingCartCreate(**{'name': 'Carts Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Carts.'}), ShoppingCartCreate(**{'name': 'Carts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Carts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
