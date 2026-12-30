"""Application service tests for Incidents."""
from __future__ import annotations

import pytest

from app.application.schemas.incidents import (
    TransitIncidentBulkCreate,
    TransitIncidentCreate,
    TransitIncidentUpdate,
)
from app.application.services.incidents import TransitIncidentService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.incidents import SQLiteTransitIncidentRepository


def _make_service(tmp_path) -> tuple[TransitIncidentService, EventBus]:
    repo = SQLiteTransitIncidentRepository(DatabaseManager(tmp_path / "incidents_svc.db"))
    bus = EventBus()
    return TransitIncidentService(repo=repo, event_bus=bus), bus


def test_incidents_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(TransitIncidentCreate(**{'name': 'Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Incidents.'}))
    assert created.id is not None
    updated = svc.update(created.id, TransitIncidentUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_incidents_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(TransitIncidentCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        TransitIncidentBulkCreate(items=[TransitIncidentCreate(**{'name': 'Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Incidents.'}), TransitIncidentCreate(**{'name': 'Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Incidents.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
