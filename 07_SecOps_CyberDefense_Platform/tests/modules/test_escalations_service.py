"""Application service tests for On-Call Shifts."""
from __future__ import annotations

import pytest

from app.application.schemas.escalations import (
    OnCallRotationBulkCreate,
    OnCallRotationCreate,
    OnCallRotationUpdate,
)
from app.application.services.escalations import OnCallRotationService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.escalations import SQLiteOnCallRotationRepository


def _make_service(tmp_path) -> tuple[OnCallRotationService, EventBus]:
    repo = SQLiteOnCallRotationRepository(DatabaseManager(tmp_path / "escalations_svc.db"))
    bus = EventBus()
    return OnCallRotationService(repo=repo, event_bus=bus), bus


def test_escalations_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(OnCallRotationCreate(**{'name': 'On-Call Shifts Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for On-Call Shifts.'}))
    assert created.id is not None
    updated = svc.update(created.id, OnCallRotationUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_escalations_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(OnCallRotationCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        OnCallRotationBulkCreate(items=[OnCallRotationCreate(**{'name': 'On-Call Shifts Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for On-Call Shifts.'}), OnCallRotationCreate(**{'name': 'On-Call Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for On-Call Shifts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
