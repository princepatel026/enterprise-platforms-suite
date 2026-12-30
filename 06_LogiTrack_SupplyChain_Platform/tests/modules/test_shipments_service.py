"""Application service tests for Shipments."""
from __future__ import annotations

import pytest

from app.application.schemas.shipments import (
    FreightShipmentBulkCreate,
    FreightShipmentCreate,
    FreightShipmentUpdate,
)
from app.application.services.shipments import FreightShipmentService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.shipments import SQLiteFreightShipmentRepository


def _make_service(tmp_path) -> tuple[FreightShipmentService, EventBus]:
    repo = SQLiteFreightShipmentRepository(DatabaseManager(tmp_path / "shipments_svc.db"))
    bus = EventBus()
    return FreightShipmentService(repo=repo, event_bus=bus), bus


def test_shipments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FreightShipmentCreate(**{'name': 'Shipments Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Shipments.'}))
    assert created.id is not None
    updated = svc.update(created.id, FreightShipmentUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_shipments_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FreightShipmentCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FreightShipmentBulkCreate(items=[FreightShipmentCreate(**{'name': 'Shipments Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Shipments.'}), FreightShipmentCreate(**{'name': 'Shipments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Shipments.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
