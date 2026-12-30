"""Application service tests for Fire Hydrants."""
from __future__ import annotations

import pytest

from app.application.schemas.hydrants import (
    FireHydrantBulkCreate,
    FireHydrantCreate,
    FireHydrantUpdate,
)
from app.application.services.hydrants import FireHydrantService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.hydrants import SQLiteFireHydrantRepository


def _make_service(tmp_path) -> tuple[FireHydrantService, EventBus]:
    repo = SQLiteFireHydrantRepository(DatabaseManager(tmp_path / "hydrants_svc.db"))
    bus = EventBus()
    return FireHydrantService(repo=repo, event_bus=bus), bus


def test_hydrants_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FireHydrantCreate(**{'name': 'Fire Hydrants Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Fire Hydrants.'}))
    assert created.id is not None
    updated = svc.update(created.id, FireHydrantUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_hydrants_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FireHydrantCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FireHydrantBulkCreate(items=[FireHydrantCreate(**{'name': 'Fire Hydrants Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Fire Hydrants.'}), FireHydrantCreate(**{'name': 'Fire Hydrants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Fire Hydrants.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
