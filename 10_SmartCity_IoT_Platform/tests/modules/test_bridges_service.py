"""Application service tests for Bridge Health."""
from __future__ import annotations

import pytest

from app.application.schemas.bridges import (
    BridgeHealthBulkCreate,
    BridgeHealthCreate,
    BridgeHealthUpdate,
)
from app.application.services.bridges import BridgeHealthService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.bridges import SQLiteBridgeHealthRepository


def _make_service(tmp_path) -> tuple[BridgeHealthService, EventBus]:
    repo = SQLiteBridgeHealthRepository(DatabaseManager(tmp_path / "bridges_svc.db"))
    bus = EventBus()
    return BridgeHealthService(repo=repo, event_bus=bus), bus


def test_bridges_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(BridgeHealthCreate(**{'name': 'Bridge Health Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Bridge Health.'}))
    assert created.id is not None
    updated = svc.update(created.id, BridgeHealthUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_bridges_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(BridgeHealthCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        BridgeHealthBulkCreate(items=[BridgeHealthCreate(**{'name': 'Bridge Health Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Bridge Health.'}), BridgeHealthCreate(**{'name': 'Bridge Health Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Bridge Health.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
