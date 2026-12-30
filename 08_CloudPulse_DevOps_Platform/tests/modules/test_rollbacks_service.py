"""Application service tests for Rollbacks."""
from __future__ import annotations

import pytest

from app.application.schemas.rollbacks import (
    RollbackEventBulkCreate,
    RollbackEventCreate,
    RollbackEventUpdate,
)
from app.application.services.rollbacks import RollbackEventService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.rollbacks import SQLiteRollbackEventRepository


def _make_service(tmp_path) -> tuple[RollbackEventService, EventBus]:
    repo = SQLiteRollbackEventRepository(DatabaseManager(tmp_path / "rollbacks_svc.db"))
    bus = EventBus()
    return RollbackEventService(repo=repo, event_bus=bus), bus


def test_rollbacks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(RollbackEventCreate(**{'name': 'Rollbacks Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Rollbacks.'}))
    assert created.id is not None
    updated = svc.update(created.id, RollbackEventUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_rollbacks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(RollbackEventCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        RollbackEventBulkCreate(items=[RollbackEventCreate(**{'name': 'Rollbacks Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Rollbacks.'}), RollbackEventCreate(**{'name': 'Rollbacks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Rollbacks.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
