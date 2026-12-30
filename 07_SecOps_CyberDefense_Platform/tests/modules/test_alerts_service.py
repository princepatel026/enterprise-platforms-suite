"""Application service tests for SOC Alerts."""
from __future__ import annotations

import pytest

from app.application.schemas.alerts import (
    SecurityAlertBulkCreate,
    SecurityAlertCreate,
    SecurityAlertUpdate,
)
from app.application.services.alerts import SecurityAlertService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.alerts import SQLiteSecurityAlertRepository


def _make_service(tmp_path) -> tuple[SecurityAlertService, EventBus]:
    repo = SQLiteSecurityAlertRepository(DatabaseManager(tmp_path / "alerts_svc.db"))
    bus = EventBus()
    return SecurityAlertService(repo=repo, event_bus=bus), bus


def test_alerts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SecurityAlertCreate(**{'name': 'SOC Alerts Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for SOC Alerts.'}))
    assert created.id is not None
    updated = svc.update(created.id, SecurityAlertUpdate(notes="updated note"))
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
        svc.create(SecurityAlertCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SecurityAlertBulkCreate(items=[SecurityAlertCreate(**{'name': 'SOC Alerts Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for SOC Alerts.'}), SecurityAlertCreate(**{'name': 'SOC Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for SOC Alerts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
