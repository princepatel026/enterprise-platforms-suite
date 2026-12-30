"""Application service tests for Edge Gateways."""
from __future__ import annotations

import pytest

from app.application.schemas.gateways import (
    EdgeGatewayBulkCreate,
    EdgeGatewayCreate,
    EdgeGatewayUpdate,
)
from app.application.services.gateways import EdgeGatewayService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.gateways import SQLiteEdgeGatewayRepository


def _make_service(tmp_path) -> tuple[EdgeGatewayService, EventBus]:
    repo = SQLiteEdgeGatewayRepository(DatabaseManager(tmp_path / "gateways_svc.db"))
    bus = EventBus()
    return EdgeGatewayService(repo=repo, event_bus=bus), bus


def test_gateways_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(EdgeGatewayCreate(**{'name': 'Edge Gateways Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Edge Gateways.'}))
    assert created.id is not None
    updated = svc.update(created.id, EdgeGatewayUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_gateways_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(EdgeGatewayCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        EdgeGatewayBulkCreate(items=[EdgeGatewayCreate(**{'name': 'Edge Gateways Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Edge Gateways.'}), EdgeGatewayCreate(**{'name': 'Edge Gateways Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Edge Gateways.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
