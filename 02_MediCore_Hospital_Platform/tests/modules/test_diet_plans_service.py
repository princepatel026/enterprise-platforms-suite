"""Application service tests for Diet Plans."""
from __future__ import annotations

import pytest

from app.application.schemas.diet_plans import (
    DietOrderBulkCreate,
    DietOrderCreate,
    DietOrderUpdate,
)
from app.application.services.diet_plans import DietOrderService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.diet_plans import SQLiteDietOrderRepository


def _make_service(tmp_path) -> tuple[DietOrderService, EventBus]:
    repo = SQLiteDietOrderRepository(DatabaseManager(tmp_path / "diet_plans_svc.db"))
    bus = EventBus()
    return DietOrderService(repo=repo, event_bus=bus), bus


def test_diet_plans_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(DietOrderCreate(**{'name': 'Diet Plans Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Diet Plans.'}))
    assert created.id is not None
    updated = svc.update(created.id, DietOrderUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_diet_plans_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(DietOrderCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        DietOrderBulkCreate(items=[DietOrderCreate(**{'name': 'Diet Plans Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Diet Plans.'}), DietOrderCreate(**{'name': 'Diet Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Diet Plans.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
