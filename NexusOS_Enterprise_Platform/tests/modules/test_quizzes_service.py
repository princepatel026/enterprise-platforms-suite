"""Application service tests for Quiz Bank."""
from __future__ import annotations

import pytest

from app.application.schemas.quizzes import (
    QuizRecordBulkCreate,
    QuizRecordCreate,
    QuizRecordUpdate,
)
from app.application.services.quizzes import QuizRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.quizzes import SQLiteQuizRecordRepository


def _make_service(tmp_path) -> tuple[QuizRecordService, EventBus]:
    repo = SQLiteQuizRecordRepository(DatabaseManager(tmp_path / "quizzes_svc.db"))
    bus = EventBus()
    return QuizRecordService(repo=repo, event_bus=bus), bus


def test_quizzes_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(QuizRecordCreate(**{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'}))
    assert created.id is not None
    updated = svc.update(created.id, QuizRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.score_pct == created.score_pct + 5
    svc.transition_status(created.id, 'failed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_quizzes_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(QuizRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        QuizRecordBulkCreate(items=[QuizRecordCreate(**{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'}), QuizRecordCreate(**{'name': 'Security Basics Quiz', 'category': 'security', 'status': 'attempted', 'score_pct': 68, 'attempts': 1, 'pass_pct': 75, 'priority': 1, 'notes': 'Review OWASP Top 10'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
