"""Application service tests for Host Assets."""
from __future__ import annotations

import pytest

from app.application.schemas.assets import (
    ProtectedHostBulkCreate,
    ProtectedHostCreate,
    ProtectedHostUpdate,
)
from app.application.services.assets import ProtectedHostService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.assets import SQLiteProtectedHostRepository


def _make_service(tmp_path) -> tuple[ProtectedHostService, EventBus]:
    repo = SQLiteProtectedHostRepository(DatabaseManager(tmp_path / "assets_svc.db"))
    bus = EventBus()
    return ProtectedHostService(repo=repo, event_bus=bus), bus


def test_assets_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ProtectedHostCreate(**{'name': 'Host Assets Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Host Assets.'}))
    assert created.id is not None
    updated = svc.update(created.id, ProtectedHostUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_assets_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ProtectedHostCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ProtectedHostBulkCreate(items=[ProtectedHostCreate(**{'name': 'Host Assets Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Host Assets.'}), ProtectedHostCreate(**{'name': 'Host Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Host Assets.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
