"""Application service tests for Webhook Manager."""
from __future__ import annotations

import pytest

from app.application.schemas.webhooks import (
    WebhookSubBulkCreate,
    WebhookSubCreate,
    WebhookSubUpdate,
)
from app.application.services.webhooks import WebhookSubService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.webhooks import SQLiteWebhookSubRepository


def _make_service(tmp_path) -> tuple[WebhookSubService, EventBus]:
    repo = SQLiteWebhookSubRepository(DatabaseManager(tmp_path / "webhooks_svc.db"))
    bus = EventBus()
    return WebhookSubService(repo=repo, event_bus=bus), bus


def test_webhooks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(WebhookSubCreate(**{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'}))
    assert created.id is not None
    updated = svc.update(created.id, WebhookSubUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.deliveries == created.deliveries + 5
    svc.transition_status(created.id, 'disabled')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_webhooks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(WebhookSubCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        WebhookSubBulkCreate(items=[WebhookSubCreate(**{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'}), WebhookSubCreate(**{'name': 'Analytics Sink', 'category': 'metrics', 'status': 'paused', 'deliveries': 45, 'failures': 4, 'max_retries': 3, 'priority': 3, 'notes': 'https://sink.example.com/b'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
