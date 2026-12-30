"""Application service tests for Notification Center."""
from __future__ import annotations

import pytest

from app.application.schemas.notifications import (
    NotificationBulkCreate,
    NotificationCreate,
    NotificationUpdate,
)
from app.application.services.notifications import NotificationService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.notifications import SQLiteNotificationRepository


def _make_service(tmp_path) -> tuple[NotificationService, EventBus]:
    repo = SQLiteNotificationRepository(DatabaseManager(tmp_path / "notifications_svc.db"))
    bus = EventBus()
    return NotificationService(repo=repo, event_bus=bus), bus


def test_notifications_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(NotificationCreate(**{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'}))
    assert created.id is not None
    updated = svc.update(created.id, NotificationUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.severity == created.severity + 5
    svc.transition_status(created.id, 'dismissed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_notifications_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(NotificationCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        NotificationBulkCreate(items=[NotificationCreate(**{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'}), NotificationCreate(**{'name': 'Invoice Due Soon', 'category': 'finance', 'status': 'read', 'severity': 3, 'retry_count': 1, 'ttl_hours': 72, 'priority': 1, 'notes': 'INV-2026-001'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
