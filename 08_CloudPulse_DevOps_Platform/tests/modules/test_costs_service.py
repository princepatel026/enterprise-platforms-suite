"""Application service tests for FinOps Costs."""
from __future__ import annotations

import pytest

from app.application.schemas.costs import (
    CloudCostBulkCreate,
    CloudCostCreate,
    CloudCostUpdate,
)
from app.application.services.costs import CloudCostService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.costs import SQLiteCloudCostRepository


def _make_service(tmp_path) -> tuple[CloudCostService, EventBus]:
    repo = SQLiteCloudCostRepository(DatabaseManager(tmp_path / "costs_svc.db"))
    bus = EventBus()
    return CloudCostService(repo=repo, event_bus=bus), bus


def test_costs_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CloudCostCreate(**{'name': 'FinOps Costs Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for FinOps Costs.'}))
    assert created.id is not None
    updated = svc.update(created.id, CloudCostUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_costs_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CloudCostCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CloudCostBulkCreate(items=[CloudCostCreate(**{'name': 'FinOps Costs Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for FinOps Costs.'}), CloudCostCreate(**{'name': 'FinOps Costs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for FinOps Costs.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
