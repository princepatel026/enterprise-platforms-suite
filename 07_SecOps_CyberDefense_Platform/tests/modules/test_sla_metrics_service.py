"""Application service tests for SLA Metrics."""
from __future__ import annotations

import pytest

from app.application.schemas.sla_metrics import (
    MttrMetricBulkCreate,
    MttrMetricCreate,
    MttrMetricUpdate,
)
from app.application.services.sla_metrics import MttrMetricService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.sla_metrics import SQLiteMttrMetricRepository


def _make_service(tmp_path) -> tuple[MttrMetricService, EventBus]:
    repo = SQLiteMttrMetricRepository(DatabaseManager(tmp_path / "sla_metrics_svc.db"))
    bus = EventBus()
    return MttrMetricService(repo=repo, event_bus=bus), bus


def test_sla_metrics_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(MttrMetricCreate(**{'name': 'SLA Metrics Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for SLA Metrics.'}))
    assert created.id is not None
    updated = svc.update(created.id, MttrMetricUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_sla_metrics_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(MttrMetricCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        MttrMetricBulkCreate(items=[MttrMetricCreate(**{'name': 'SLA Metrics Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for SLA Metrics.'}), MttrMetricCreate(**{'name': 'SLA Metrics Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for SLA Metrics.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
