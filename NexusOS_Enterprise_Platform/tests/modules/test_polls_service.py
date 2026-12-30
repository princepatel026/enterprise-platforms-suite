"""Application service tests for Poll & Voting Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.polls import (
    PollRecordBulkCreate,
    PollRecordCreate,
    PollRecordUpdate,
)
from app.application.services.polls import PollRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.polls import SQLitePollRecordRepository


def _make_service(tmp_path) -> tuple[PollRecordService, EventBus]:
    repo = SQLitePollRecordRepository(DatabaseManager(tmp_path / "polls_svc.db"))
    bus = EventBus()
    return PollRecordService(repo=repo, event_bus=bus), bus


def test_polls_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PollRecordCreate(**{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'}))
    assert created.id is not None
    updated = svc.update(created.id, PollRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.votes_cast == created.votes_cast + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_polls_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PollRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PollRecordBulkCreate(items=[PollRecordCreate(**{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'}), PollRecordCreate(**{'name': 'Office Lunch Choice', 'category': 'social', 'status': 'closed', 'votes_cast': 18, 'options_count': 3, 'target_votes': 15, 'priority': 4, 'notes': 'Winner: Thai'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
