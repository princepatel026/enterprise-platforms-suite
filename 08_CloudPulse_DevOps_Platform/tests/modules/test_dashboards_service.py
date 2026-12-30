"""Application service tests for Dashboards."""
from __future__ import annotations

import pytest

from app.application.schemas.dashboards import (
    MetricBoardBulkCreate,
    MetricBoardCreate,
    MetricBoardUpdate,
)
from app.application.services.dashboards import MetricBoardService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.dashboards import SQLiteMetricBoardRepository


def _make_service(tmp_path) -> tuple[MetricBoardService, EventBus]:
    repo = SQLiteMetricBoardRepository(DatabaseManager(tmp_path / "dashboards_svc.db"))
    bus = EventBus()
    return MetricBoardService(repo=repo, event_bus=bus), bus


def test_dashboards_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(MetricBoardCreate(**{'name': 'Dashboards Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Dashboards.'}))
    assert created.id is not None
    updated = svc.update(created.id, MetricBoardUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_dashboards_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(MetricBoardCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        MetricBoardBulkCreate(items=[MetricBoardCreate(**{'name': 'Dashboards Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Dashboards.'}), MetricBoardCreate(**{'name': 'Dashboards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Dashboards.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
