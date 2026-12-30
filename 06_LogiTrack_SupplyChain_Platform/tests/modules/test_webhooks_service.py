"""Application service tests for Webhooks."""
from __future__ import annotations

import pytest

from app.application.schemas.webhooks import (
    TrackWebhookBulkCreate,
    TrackWebhookCreate,
    TrackWebhookUpdate,
)
from app.application.services.webhooks import TrackWebhookService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.webhooks import SQLiteTrackWebhookRepository


def _make_service(tmp_path) -> tuple[TrackWebhookService, EventBus]:
    repo = SQLiteTrackWebhookRepository(DatabaseManager(tmp_path / "webhooks_svc.db"))
    bus = EventBus()
    return TrackWebhookService(repo=repo, event_bus=bus), bus


def test_webhooks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(TrackWebhookCreate(**{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Webhooks.'}))
    assert created.id is not None
    updated = svc.update(created.id, TrackWebhookUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_webhooks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(TrackWebhookCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        TrackWebhookBulkCreate(items=[TrackWebhookCreate(**{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Webhooks.'}), TrackWebhookCreate(**{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Webhooks.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
