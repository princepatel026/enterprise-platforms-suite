"""Application service tests for City Buses."""
from __future__ import annotations

import pytest

from app.application.schemas.transit_buses import (
    TransitBusBulkCreate,
    TransitBusCreate,
    TransitBusUpdate,
)
from app.application.services.transit_buses import TransitBusService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.transit_buses import SQLiteTransitBusRepository


def _make_service(tmp_path) -> tuple[TransitBusService, EventBus]:
    repo = SQLiteTransitBusRepository(DatabaseManager(tmp_path / "transit_buses_svc.db"))
    bus = EventBus()
    return TransitBusService(repo=repo, event_bus=bus), bus


def test_transit_buses_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(TransitBusCreate(**{'name': 'City Buses Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for City Buses.'}))
    assert created.id is not None
    updated = svc.update(created.id, TransitBusUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_transit_buses_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(TransitBusCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        TransitBusBulkCreate(items=[TransitBusCreate(**{'name': 'City Buses Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for City Buses.'}), TransitBusCreate(**{'name': 'City Buses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for City Buses.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
