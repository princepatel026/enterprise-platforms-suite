"""Application service tests for Collaterals."""
from __future__ import annotations

import pytest

from app.application.schemas.collaterals import (
    CollateralAssetBulkCreate,
    CollateralAssetCreate,
    CollateralAssetUpdate,
)
from app.application.services.collaterals import CollateralAssetService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.collaterals import SQLiteCollateralAssetRepository


def _make_service(tmp_path) -> tuple[CollateralAssetService, EventBus]:
    repo = SQLiteCollateralAssetRepository(DatabaseManager(tmp_path / "collaterals_svc.db"))
    bus = EventBus()
    return CollateralAssetService(repo=repo, event_bus=bus), bus


def test_collaterals_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CollateralAssetCreate(**{'name': 'Collaterals Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Collaterals.'}))
    assert created.id is not None
    updated = svc.update(created.id, CollateralAssetUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_collaterals_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CollateralAssetCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CollateralAssetBulkCreate(items=[CollateralAssetCreate(**{'name': 'Collaterals Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Collaterals.'}), CollateralAssetCreate(**{'name': 'Collaterals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Collaterals.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
