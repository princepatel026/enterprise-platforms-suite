"""Application service tests for Uptime Monitor."""
from __future__ import annotations

import pytest

from app.application.schemas.uptime_checks import (
    UptimeCheckBulkCreate,
    UptimeCheckCreate,
    UptimeCheckUpdate,
)
from app.application.services.uptime_checks import UptimeCheckService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.uptime_checks import SQLiteUptimeCheckRepository


def _make_service(tmp_path) -> tuple[UptimeCheckService, EventBus]:
    repo = SQLiteUptimeCheckRepository(DatabaseManager(tmp_path / "uptime_checks_svc.db"))
    bus = EventBus()
    return UptimeCheckService(repo=repo, event_bus=bus), bus


def test_uptime_checks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(UptimeCheckCreate(**{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'}))
    assert created.id is not None
    updated = svc.update(created.id, UptimeCheckUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.latency_ms == created.latency_ms + 5
    svc.transition_status(created.id, 'paused')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_uptime_checks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(UptimeCheckCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        UptimeCheckBulkCreate(items=[UptimeCheckCreate(**{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'}), UptimeCheckCreate(**{'name': 'Docs Static Site', 'category': 'web', 'status': 'up', 'latency_ms': 19, 'checks_passed': 1440, 'sla_ms': 300, 'priority': 3, 'notes': 'CDN edge'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
