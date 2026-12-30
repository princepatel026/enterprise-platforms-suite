"""Application service tests for Goal & Milestone Planner."""
from __future__ import annotations

import pytest

from app.application.schemas.goals import (
    GoalBulkCreate,
    GoalCreate,
    GoalUpdate,
)
from app.application.services.goals import GoalService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.goals import SQLiteGoalRepository


def _make_service(tmp_path) -> tuple[GoalService, EventBus]:
    repo = SQLiteGoalRepository(DatabaseManager(tmp_path / "goals_svc.db"))
    bus = EventBus()
    return GoalService(repo=repo, event_bus=bus), bus


def test_goals_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(GoalCreate(**{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'}))
    assert created.id is not None
    updated = svc.update(created.id, GoalUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.milestones_done == created.milestones_done + 5
    svc.transition_status(created.id, 'paused')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_goals_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(GoalCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        GoalBulkCreate(items=[GoalCreate(**{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'}), GoalCreate(**{'name': 'Run Half Marathon', 'category': 'fitness', 'status': 'planned', 'milestones_done': 1, 'confidence_score': 4, 'milestones_total': 6, 'priority': 2, 'notes': '12-week plan'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
