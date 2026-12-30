"""Application service tests for Intersections."""
from __future__ import annotations

import pytest

from app.application.schemas.intersections import (
    IntersectionBulkCreate,
    IntersectionCreate,
    IntersectionUpdate,
)
from app.application.services.intersections import IntersectionService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.intersections import SQLiteIntersectionRepository


def _make_service(tmp_path) -> tuple[IntersectionService, EventBus]:
    repo = SQLiteIntersectionRepository(DatabaseManager(tmp_path / "intersections_svc.db"))
    bus = EventBus()
    return IntersectionService(repo=repo, event_bus=bus), bus


def test_intersections_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(IntersectionCreate(**{'name': 'Intersections Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Intersections.'}))
    assert created.id is not None
    updated = svc.update(created.id, IntersectionUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_intersections_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(IntersectionCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        IntersectionBulkCreate(items=[IntersectionCreate(**{'name': 'Intersections Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Intersections.'}), IntersectionCreate(**{'name': 'Intersections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Intersections.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
