"""Application service tests for Waste Bins."""
from __future__ import annotations

import pytest

from app.application.schemas.waste_bins import (
    WasteBinBulkCreate,
    WasteBinCreate,
    WasteBinUpdate,
)
from app.application.services.waste_bins import WasteBinService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.waste_bins import SQLiteWasteBinRepository


def _make_service(tmp_path) -> tuple[WasteBinService, EventBus]:
    repo = SQLiteWasteBinRepository(DatabaseManager(tmp_path / "waste_bins_svc.db"))
    bus = EventBus()
    return WasteBinService(repo=repo, event_bus=bus), bus


def test_waste_bins_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(WasteBinCreate(**{'name': 'Waste Bins Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Waste Bins.'}))
    assert created.id is not None
    updated = svc.update(created.id, WasteBinUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_waste_bins_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(WasteBinCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        WasteBinBulkCreate(items=[WasteBinCreate(**{'name': 'Waste Bins Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Waste Bins.'}), WasteBinCreate(**{'name': 'Waste Bins Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Waste Bins.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
