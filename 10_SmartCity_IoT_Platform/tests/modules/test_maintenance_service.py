"""Application service tests for Field Crews."""
from __future__ import annotations

import pytest

from app.application.schemas.maintenance import (
    CrewWorkOrderBulkCreate,
    CrewWorkOrderCreate,
    CrewWorkOrderUpdate,
)
from app.application.services.maintenance import CrewWorkOrderService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.maintenance import SQLiteCrewWorkOrderRepository


def _make_service(tmp_path) -> tuple[CrewWorkOrderService, EventBus]:
    repo = SQLiteCrewWorkOrderRepository(DatabaseManager(tmp_path / "maintenance_svc.db"))
    bus = EventBus()
    return CrewWorkOrderService(repo=repo, event_bus=bus), bus


def test_maintenance_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CrewWorkOrderCreate(**{'name': 'Field Crews Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Field Crews.'}))
    assert created.id is not None
    updated = svc.update(created.id, CrewWorkOrderUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_maintenance_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CrewWorkOrderCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CrewWorkOrderBulkCreate(items=[CrewWorkOrderCreate(**{'name': 'Field Crews Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Field Crews.'}), CrewWorkOrderCreate(**{'name': 'Field Crews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Field Crews.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
