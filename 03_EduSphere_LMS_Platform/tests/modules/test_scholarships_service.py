"""Application service tests for Scholarships."""
from __future__ import annotations

import pytest

from app.application.schemas.scholarships import (
    ScholarshipBulkCreate,
    ScholarshipCreate,
    ScholarshipUpdate,
)
from app.application.services.scholarships import ScholarshipService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.scholarships import SQLiteScholarshipRepository


def _make_service(tmp_path) -> tuple[ScholarshipService, EventBus]:
    repo = SQLiteScholarshipRepository(DatabaseManager(tmp_path / "scholarships_svc.db"))
    bus = EventBus()
    return ScholarshipService(repo=repo, event_bus=bus), bus


def test_scholarships_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ScholarshipCreate(**{'name': 'Scholarships Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Scholarships.'}))
    assert created.id is not None
    updated = svc.update(created.id, ScholarshipUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_scholarships_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ScholarshipCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ScholarshipBulkCreate(items=[ScholarshipCreate(**{'name': 'Scholarships Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Scholarships.'}), ScholarshipCreate(**{'name': 'Scholarships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Scholarships.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
