"""Application service tests for Stock Levels."""
from __future__ import annotations

import pytest

from app.application.schemas.stock_levels import (
    StockBalanceBulkCreate,
    StockBalanceCreate,
    StockBalanceUpdate,
)
from app.application.services.stock_levels import StockBalanceService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.stock_levels import SQLiteStockBalanceRepository


def _make_service(tmp_path) -> tuple[StockBalanceService, EventBus]:
    repo = SQLiteStockBalanceRepository(DatabaseManager(tmp_path / "stock_levels_svc.db"))
    bus = EventBus()
    return StockBalanceService(repo=repo, event_bus=bus), bus


def test_stock_levels_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(StockBalanceCreate(**{'name': 'Stock Levels Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Stock Levels.'}))
    assert created.id is not None
    updated = svc.update(created.id, StockBalanceUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_stock_levels_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(StockBalanceCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        StockBalanceBulkCreate(items=[StockBalanceCreate(**{'name': 'Stock Levels Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Stock Levels.'}), StockBalanceCreate(**{'name': 'Stock Levels Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Stock Levels.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
