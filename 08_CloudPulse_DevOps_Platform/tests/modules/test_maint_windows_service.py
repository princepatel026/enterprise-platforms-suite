"""Application service tests for Maintenance."""
from __future__ import annotations

import pytest

from app.application.schemas.maint_windows import (
    MaintWindowBulkCreate,
    MaintWindowCreate,
    MaintWindowUpdate,
)
from app.application.services.maint_windows import MaintWindowService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.maint_windows import SQLiteMaintWindowRepository


def _make_service(tmp_path) -> tuple[MaintWindowService, EventBus]:
    repo = SQLiteMaintWindowRepository(DatabaseManager(tmp_path / "maint_windows_svc.db"))
    bus = EventBus()
    return MaintWindowService(repo=repo, event_bus=bus), bus


def test_maint_windows_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(MaintWindowCreate(**{'name': 'Maintenance Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Maintenance.'}))
    assert created.id is not None
    updated = svc.update(created.id, MaintWindowUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_maint_windows_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(MaintWindowCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        MaintWindowBulkCreate(items=[MaintWindowCreate(**{'name': 'Maintenance Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Maintenance.'}), MaintWindowCreate(**{'name': 'Maintenance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Maintenance.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
