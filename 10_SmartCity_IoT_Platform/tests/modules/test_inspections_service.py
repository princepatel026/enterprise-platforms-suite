"""Application service tests for Inspections."""
from __future__ import annotations

import pytest

from app.application.schemas.inspections import (
    SiteInspectionBulkCreate,
    SiteInspectionCreate,
    SiteInspectionUpdate,
)
from app.application.services.inspections import SiteInspectionService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.inspections import SQLiteSiteInspectionRepository


def _make_service(tmp_path) -> tuple[SiteInspectionService, EventBus]:
    repo = SQLiteSiteInspectionRepository(DatabaseManager(tmp_path / "inspections_svc.db"))
    bus = EventBus()
    return SiteInspectionService(repo=repo, event_bus=bus), bus


def test_inspections_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SiteInspectionCreate(**{'name': 'Inspections Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}))
    assert created.id is not None
    updated = svc.update(created.id, SiteInspectionUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_inspections_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SiteInspectionCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SiteInspectionBulkCreate(items=[SiteInspectionCreate(**{'name': 'Inspections Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}), SiteInspectionCreate(**{'name': 'Inspections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Inspections.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
