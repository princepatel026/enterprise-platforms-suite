"""Application service tests for 360 Feedback."""
from __future__ import annotations

import pytest

from app.application.schemas.feedback import (
    PeerFeedbackBulkCreate,
    PeerFeedbackCreate,
    PeerFeedbackUpdate,
)
from app.application.services.feedback import PeerFeedbackService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.feedback import SQLitePeerFeedbackRepository


def _make_service(tmp_path) -> tuple[PeerFeedbackService, EventBus]:
    repo = SQLitePeerFeedbackRepository(DatabaseManager(tmp_path / "feedback_svc.db"))
    bus = EventBus()
    return PeerFeedbackService(repo=repo, event_bus=bus), bus


def test_feedback_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PeerFeedbackCreate(**{'name': '360 Feedback Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for 360 Feedback.'}))
    assert created.id is not None
    updated = svc.update(created.id, PeerFeedbackUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_feedback_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PeerFeedbackCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PeerFeedbackBulkCreate(items=[PeerFeedbackCreate(**{'name': '360 Feedback Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for 360 Feedback.'}), PeerFeedbackCreate(**{'name': '360 Feedback Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for 360 Feedback.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
