"""Application service tests for Streetlights."""
from __future__ import annotations

import pytest

from app.application.schemas.streetlights import (
    SmartLightBulkCreate,
    SmartLightCreate,
    SmartLightUpdate,
)
from app.application.services.streetlights import SmartLightService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.streetlights import SQLiteSmartLightRepository


def _make_service(tmp_path) -> tuple[SmartLightService, EventBus]:
    repo = SQLiteSmartLightRepository(DatabaseManager(tmp_path / "streetlights_svc.db"))
    bus = EventBus()
    return SmartLightService(repo=repo, event_bus=bus), bus


def test_streetlights_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SmartLightCreate(**{'name': 'Streetlights Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Streetlights.'}))
    assert created.id is not None
    updated = svc.update(created.id, SmartLightUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_streetlights_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SmartLightCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SmartLightBulkCreate(items=[SmartLightCreate(**{'name': 'Streetlights Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Streetlights.'}), SmartLightCreate(**{'name': 'Streetlights Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Streetlights.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
