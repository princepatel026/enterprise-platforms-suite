"""Application service tests for Loading Docks."""
from __future__ import annotations

import pytest

from app.application.schemas.docks import (
    LoadingDockBulkCreate,
    LoadingDockCreate,
    LoadingDockUpdate,
)
from app.application.services.docks import LoadingDockService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.docks import SQLiteLoadingDockRepository


def _make_service(tmp_path) -> tuple[LoadingDockService, EventBus]:
    repo = SQLiteLoadingDockRepository(DatabaseManager(tmp_path / "docks_svc.db"))
    bus = EventBus()
    return LoadingDockService(repo=repo, event_bus=bus), bus


def test_docks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(LoadingDockCreate(**{'name': 'Loading Docks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Loading Docks.'}))
    assert created.id is not None
    updated = svc.update(created.id, LoadingDockUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_docks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(LoadingDockCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        LoadingDockBulkCreate(items=[LoadingDockCreate(**{'name': 'Loading Docks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Loading Docks.'}), LoadingDockCreate(**{'name': 'Loading Docks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Loading Docks.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
