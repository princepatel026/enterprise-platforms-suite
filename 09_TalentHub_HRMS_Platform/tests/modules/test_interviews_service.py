"""Application service tests for Interviews."""
from __future__ import annotations

import pytest

from app.application.schemas.interviews import (
    InterviewRoundBulkCreate,
    InterviewRoundCreate,
    InterviewRoundUpdate,
)
from app.application.services.interviews import InterviewRoundService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.interviews import SQLiteInterviewRoundRepository


def _make_service(tmp_path) -> tuple[InterviewRoundService, EventBus]:
    repo = SQLiteInterviewRoundRepository(DatabaseManager(tmp_path / "interviews_svc.db"))
    bus = EventBus()
    return InterviewRoundService(repo=repo, event_bus=bus), bus


def test_interviews_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(InterviewRoundCreate(**{'name': 'Interviews Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Interviews.'}))
    assert created.id is not None
    updated = svc.update(created.id, InterviewRoundUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_interviews_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(InterviewRoundCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        InterviewRoundBulkCreate(items=[InterviewRoundCreate(**{'name': 'Interviews Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Interviews.'}), InterviewRoundCreate(**{'name': 'Interviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Interviews.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
