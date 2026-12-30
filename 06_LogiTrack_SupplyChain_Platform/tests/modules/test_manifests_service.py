"""Application service tests for Manifests."""
from __future__ import annotations

import pytest

from app.application.schemas.manifests import (
    CargoManifestBulkCreate,
    CargoManifestCreate,
    CargoManifestUpdate,
)
from app.application.services.manifests import CargoManifestService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.manifests import SQLiteCargoManifestRepository


def _make_service(tmp_path) -> tuple[CargoManifestService, EventBus]:
    repo = SQLiteCargoManifestRepository(DatabaseManager(tmp_path / "manifests_svc.db"))
    bus = EventBus()
    return CargoManifestService(repo=repo, event_bus=bus), bus


def test_manifests_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CargoManifestCreate(**{'name': 'Manifests Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Manifests.'}))
    assert created.id is not None
    updated = svc.update(created.id, CargoManifestUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_manifests_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CargoManifestCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CargoManifestBulkCreate(items=[CargoManifestCreate(**{'name': 'Manifests Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Manifests.'}), CargoManifestCreate(**{'name': 'Manifests Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Manifests.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
