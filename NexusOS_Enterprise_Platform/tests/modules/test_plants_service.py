"""Application service tests for Plant Care Schedule."""
from __future__ import annotations

import pytest

from app.application.schemas.plants import (
    PlantCareBulkCreate,
    PlantCareCreate,
    PlantCareUpdate,
)
from app.application.services.plants import PlantCareService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.plants import SQLitePlantCareRepository


def _make_service(tmp_path) -> tuple[PlantCareService, EventBus]:
    repo = SQLitePlantCareRepository(DatabaseManager(tmp_path / "plants_svc.db"))
    bus = EventBus()
    return PlantCareService(repo=repo, event_bus=bus), bus


def test_plants_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PlantCareCreate(**{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'}))
    assert created.id is not None
    updated = svc.update(created.id, PlantCareUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.days_since_water == created.days_since_water + 5
    svc.transition_status(created.id, 'dormant')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_plants_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PlantCareCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PlantCareBulkCreate(items=[PlantCareCreate(**{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'}), PlantCareCreate(**{'name': 'Snake Plant', 'category': 'succulent', 'status': 'needs_water', 'days_since_water': 14, 'health_score': 8, 'interval_days': 14, 'priority': 3, 'notes': 'Bedroom corner'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
