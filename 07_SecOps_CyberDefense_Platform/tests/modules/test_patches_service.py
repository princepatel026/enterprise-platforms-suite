"""Application service tests for Patch Tracking."""
from __future__ import annotations

import pytest

from app.application.schemas.patches import (
    PatchTaskBulkCreate,
    PatchTaskCreate,
    PatchTaskUpdate,
)
from app.application.services.patches import PatchTaskService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.patches import SQLitePatchTaskRepository


def _make_service(tmp_path) -> tuple[PatchTaskService, EventBus]:
    repo = SQLitePatchTaskRepository(DatabaseManager(tmp_path / "patches_svc.db"))
    bus = EventBus()
    return PatchTaskService(repo=repo, event_bus=bus), bus


def test_patches_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PatchTaskCreate(**{'name': 'Patch Tracking Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Patch Tracking.'}))
    assert created.id is not None
    updated = svc.update(created.id, PatchTaskUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_patches_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PatchTaskCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PatchTaskBulkCreate(items=[PatchTaskCreate(**{'name': 'Patch Tracking Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Patch Tracking.'}), PatchTaskCreate(**{'name': 'Patch Tracking Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Patch Tracking.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
