"""Application service tests for Shelters."""
from __future__ import annotations

import pytest

from app.application.schemas.shelters import (
    PublicShelterBulkCreate,
    PublicShelterCreate,
    PublicShelterUpdate,
)
from app.application.services.shelters import PublicShelterService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.shelters import SQLitePublicShelterRepository


def _make_service(tmp_path) -> tuple[PublicShelterService, EventBus]:
    repo = SQLitePublicShelterRepository(DatabaseManager(tmp_path / "shelters_svc.db"))
    bus = EventBus()
    return PublicShelterService(repo=repo, event_bus=bus), bus


def test_shelters_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PublicShelterCreate(**{'name': 'Shelters Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Shelters.'}))
    assert created.id is not None
    updated = svc.update(created.id, PublicShelterUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_shelters_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PublicShelterCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PublicShelterBulkCreate(items=[PublicShelterCreate(**{'name': 'Shelters Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Shelters.'}), PublicShelterCreate(**{'name': 'Shelters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Shelters.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
