"""Application service tests for Flood Alerts."""
from __future__ import annotations

import pytest

from app.application.schemas.flood_alerts import (
    FloodSensorBulkCreate,
    FloodSensorCreate,
    FloodSensorUpdate,
)
from app.application.services.flood_alerts import FloodSensorService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.flood_alerts import SQLiteFloodSensorRepository


def _make_service(tmp_path) -> tuple[FloodSensorService, EventBus]:
    repo = SQLiteFloodSensorRepository(DatabaseManager(tmp_path / "flood_alerts_svc.db"))
    bus = EventBus()
    return FloodSensorService(repo=repo, event_bus=bus), bus


def test_flood_alerts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FloodSensorCreate(**{'name': 'Flood Alerts Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Flood Alerts.'}))
    assert created.id is not None
    updated = svc.update(created.id, FloodSensorUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_flood_alerts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FloodSensorCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FloodSensorBulkCreate(items=[FloodSensorCreate(**{'name': 'Flood Alerts Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Flood Alerts.'}), FloodSensorCreate(**{'name': 'Flood Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Flood Alerts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
