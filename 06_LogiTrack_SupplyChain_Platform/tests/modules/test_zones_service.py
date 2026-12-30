"""Application service tests for Zones."""
from __future__ import annotations

import pytest

from app.application.schemas.zones import (
    DeliveryZoneBulkCreate,
    DeliveryZoneCreate,
    DeliveryZoneUpdate,
)
from app.application.services.zones import DeliveryZoneService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.zones import SQLiteDeliveryZoneRepository


def _make_service(tmp_path) -> tuple[DeliveryZoneService, EventBus]:
    repo = SQLiteDeliveryZoneRepository(DatabaseManager(tmp_path / "zones_svc.db"))
    bus = EventBus()
    return DeliveryZoneService(repo=repo, event_bus=bus), bus


def test_zones_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(DeliveryZoneCreate(**{'name': 'Zones Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Zones.'}))
    assert created.id is not None
    updated = svc.update(created.id, DeliveryZoneUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_zones_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(DeliveryZoneCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        DeliveryZoneBulkCreate(items=[DeliveryZoneCreate(**{'name': 'Zones Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Zones.'}), DeliveryZoneCreate(**{'name': 'Zones Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Zones.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
