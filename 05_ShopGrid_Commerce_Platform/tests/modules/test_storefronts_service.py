"""Application service tests for Storefronts."""
from __future__ import annotations

import pytest

from app.application.schemas.storefronts import (
    StorefrontBulkCreate,
    StorefrontCreate,
    StorefrontUpdate,
)
from app.application.services.storefronts import StorefrontService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.storefronts import SQLiteStorefrontRepository


def _make_service(tmp_path) -> tuple[StorefrontService, EventBus]:
    repo = SQLiteStorefrontRepository(DatabaseManager(tmp_path / "storefronts_svc.db"))
    bus = EventBus()
    return StorefrontService(repo=repo, event_bus=bus), bus


def test_storefronts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(StorefrontCreate(**{'name': 'Storefronts Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Storefronts.'}))
    assert created.id is not None
    updated = svc.update(created.id, StorefrontUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_storefronts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(StorefrontCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        StorefrontBulkCreate(items=[StorefrontCreate(**{'name': 'Storefronts Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Storefronts.'}), StorefrontCreate(**{'name': 'Storefronts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Storefronts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
