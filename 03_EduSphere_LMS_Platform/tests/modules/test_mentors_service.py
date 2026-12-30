"""Application service tests for Mentorships."""
from __future__ import annotations

import pytest

from app.application.schemas.mentors import (
    MentorMatchBulkCreate,
    MentorMatchCreate,
    MentorMatchUpdate,
)
from app.application.services.mentors import MentorMatchService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.mentors import SQLiteMentorMatchRepository


def _make_service(tmp_path) -> tuple[MentorMatchService, EventBus]:
    repo = SQLiteMentorMatchRepository(DatabaseManager(tmp_path / "mentors_svc.db"))
    bus = EventBus()
    return MentorMatchService(repo=repo, event_bus=bus), bus


def test_mentors_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(MentorMatchCreate(**{'name': 'Mentorships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Mentorships.'}))
    assert created.id is not None
    updated = svc.update(created.id, MentorMatchUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_mentors_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(MentorMatchCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        MentorMatchBulkCreate(items=[MentorMatchCreate(**{'name': 'Mentorships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Mentorships.'}), MentorMatchCreate(**{'name': 'Mentorships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Mentorships.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
