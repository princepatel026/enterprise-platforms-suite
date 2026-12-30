"""Application service tests for Project Portfolio."""
from __future__ import annotations

import pytest

from app.application.schemas.projects import (
    ProjectRecordBulkCreate,
    ProjectRecordCreate,
    ProjectRecordUpdate,
)
from app.application.services.projects import ProjectRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.projects import SQLiteProjectRecordRepository


def _make_service(tmp_path) -> tuple[ProjectRecordService, EventBus]:
    repo = SQLiteProjectRecordRepository(DatabaseManager(tmp_path / "projects_svc.db"))
    bus = EventBus()
    return ProjectRecordService(repo=repo, event_bus=bus), bus


def test_projects_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ProjectRecordCreate(**{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'}))
    assert created.id is not None
    updated = svc.update(created.id, ProjectRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.progress_pct == created.progress_pct + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_projects_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ProjectRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ProjectRecordBulkCreate(items=[ProjectRecordCreate(**{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'}), ProjectRecordCreate(**{'name': 'Mobile Companion', 'category': 'mobile', 'status': 'planning', 'progress_pct': 15, 'team_size': 2, 'target_pct': 100, 'priority': 3, 'notes': 'Discovery phase'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
