"""Application service tests for Cache Nodes."""
from __future__ import annotations

import pytest

from app.application.schemas.caches import (
    CacheClusterBulkCreate,
    CacheClusterCreate,
    CacheClusterUpdate,
)
from app.application.services.caches import CacheClusterService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.caches import SQLiteCacheClusterRepository


def _make_service(tmp_path) -> tuple[CacheClusterService, EventBus]:
    repo = SQLiteCacheClusterRepository(DatabaseManager(tmp_path / "caches_svc.db"))
    bus = EventBus()
    return CacheClusterService(repo=repo, event_bus=bus), bus


def test_caches_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CacheClusterCreate(**{'name': 'Cache Nodes Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Cache Nodes.'}))
    assert created.id is not None
    updated = svc.update(created.id, CacheClusterUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_caches_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CacheClusterCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CacheClusterBulkCreate(items=[CacheClusterCreate(**{'name': 'Cache Nodes Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Cache Nodes.'}), CacheClusterCreate(**{'name': 'Cache Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Cache Nodes.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
