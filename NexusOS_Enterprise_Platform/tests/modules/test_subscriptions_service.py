"""Application service tests for Subscription Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.subscriptions import (
    SubscriptionBulkCreate,
    SubscriptionCreate,
    SubscriptionUpdate,
)
from app.application.services.subscriptions import SubscriptionService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.subscriptions import SQLiteSubscriptionRepository


def _make_service(tmp_path) -> tuple[SubscriptionService, EventBus]:
    repo = SQLiteSubscriptionRepository(DatabaseManager(tmp_path / "subscriptions_svc.db"))
    bus = EventBus()
    return SubscriptionService(repo=repo, event_bus=bus), bus


def test_subscriptions_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SubscriptionCreate(**{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'}))
    assert created.id is not None
    updated = svc.update(created.id, SubscriptionUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.monthly_cents == created.monthly_cents + 5
    svc.transition_status(created.id, 'cancelled')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_subscriptions_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SubscriptionCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SubscriptionBulkCreate(items=[SubscriptionCreate(**{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'}), SubscriptionCreate(**{'name': 'Design Tool Trial', 'category': 'design', 'status': 'trial', 'monthly_cents': 1200, 'seats': 3, 'renewal_day': 28, 'priority': 3, 'notes': 'Review before renewal'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
