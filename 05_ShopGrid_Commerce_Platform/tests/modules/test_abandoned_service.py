"""Application service tests for Abandoned Carts."""
from __future__ import annotations

import pytest

from app.application.schemas.abandoned import (
    AbandonedCartBulkCreate,
    AbandonedCartCreate,
    AbandonedCartUpdate,
)
from app.application.services.abandoned import AbandonedCartService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.abandoned import SQLiteAbandonedCartRepository


def _make_service(tmp_path) -> tuple[AbandonedCartService, EventBus]:
    repo = SQLiteAbandonedCartRepository(DatabaseManager(tmp_path / "abandoned_svc.db"))
    bus = EventBus()
    return AbandonedCartService(repo=repo, event_bus=bus), bus


def test_abandoned_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AbandonedCartCreate(**{'name': 'Abandoned Carts Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Abandoned Carts.'}))
    assert created.id is not None
    updated = svc.update(created.id, AbandonedCartUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_abandoned_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AbandonedCartCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AbandonedCartBulkCreate(items=[AbandonedCartCreate(**{'name': 'Abandoned Carts Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Abandoned Carts.'}), AbandonedCartCreate(**{'name': 'Abandoned Carts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Abandoned Carts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
