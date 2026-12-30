"""Application service tests for Kanban Task Board."""
from __future__ import annotations

import pytest

from app.application.schemas.tasks import (
    TaskItemBulkCreate,
    TaskItemCreate,
    TaskItemUpdate,
)
from app.application.services.tasks import TaskItemService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.tasks import SQLiteTaskItemRepository


def _make_service(tmp_path) -> tuple[TaskItemService, EventBus]:
    repo = SQLiteTaskItemRepository(DatabaseManager(tmp_path / "tasks_svc.db"))
    bus = EventBus()
    return TaskItemService(repo=repo, event_bus=bus), bus


def test_tasks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(TaskItemCreate(**{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'}))
    assert created.id is not None
    updated = svc.update(created.id, TaskItemUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.story_points == created.story_points + 5
    svc.transition_status(created.id, 'done')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_tasks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(TaskItemCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        TaskItemBulkCreate(items=[TaskItemCreate(**{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'}), TaskItemCreate(**{'name': 'Add Export Dialog', 'category': 'frontend', 'status': 'in_progress', 'story_points': 3, 'subtasks_done': 1, 'estimate_hours': 4, 'priority': 2, 'notes': 'CSV/JSON button'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
