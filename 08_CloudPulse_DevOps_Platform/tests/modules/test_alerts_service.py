"""Application service tests for Alerts."""
from __future__ import annotations

import pytest

from app.application.schemas.alerts import (
    PagerAlertBulkCreate,
    PagerAlertCreate,
    PagerAlertUpdate,
)
from app.application.services.alerts import PagerAlertService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.alerts import SQLitePagerAlertRepository


def _make_service(tmp_path) -> tuple[PagerAlertService, EventBus]:
    repo = SQLitePagerAlertRepository(DatabaseManager(tmp_path / "alerts_svc.db"))
    bus = EventBus()
    return PagerAlertService(repo=repo, event_bus=bus), bus


def test_alerts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PagerAlertCreate(**{'name': 'Alerts Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Alerts.'}))
    assert created.id is not None
    updated = svc.update(created.id, PagerAlertUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_alerts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PagerAlertCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PagerAlertBulkCreate(items=[PagerAlertCreate(**{'name': 'Alerts Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Alerts.'}), PagerAlertCreate(**{'name': 'Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Alerts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
