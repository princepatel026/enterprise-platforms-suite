"""Application service tests for Applications."""
from __future__ import annotations

import pytest

from app.application.schemas.applications import (
    JobApplicationBulkCreate,
    JobApplicationCreate,
    JobApplicationUpdate,
)
from app.application.services.applications import JobApplicationService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.applications import SQLiteJobApplicationRepository


def _make_service(tmp_path) -> tuple[JobApplicationService, EventBus]:
    repo = SQLiteJobApplicationRepository(DatabaseManager(tmp_path / "applications_svc.db"))
    bus = EventBus()
    return JobApplicationService(repo=repo, event_bus=bus), bus


def test_applications_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(JobApplicationCreate(**{'name': 'Applications Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Applications.'}))
    assert created.id is not None
    updated = svc.update(created.id, JobApplicationUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_applications_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(JobApplicationCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        JobApplicationBulkCreate(items=[JobApplicationCreate(**{'name': 'Applications Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Applications.'}), JobApplicationCreate(**{'name': 'Applications Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Applications.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
