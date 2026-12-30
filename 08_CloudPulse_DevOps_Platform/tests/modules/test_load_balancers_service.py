"""Application service tests for Load Balancers."""
from __future__ import annotations

import pytest

from app.application.schemas.load_balancers import (
    LoadBalancerBulkCreate,
    LoadBalancerCreate,
    LoadBalancerUpdate,
)
from app.application.services.load_balancers import LoadBalancerService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.load_balancers import SQLiteLoadBalancerRepository


def _make_service(tmp_path) -> tuple[LoadBalancerService, EventBus]:
    repo = SQLiteLoadBalancerRepository(DatabaseManager(tmp_path / "load_balancers_svc.db"))
    bus = EventBus()
    return LoadBalancerService(repo=repo, event_bus=bus), bus


def test_load_balancers_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(LoadBalancerCreate(**{'name': 'Load Balancers Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Load Balancers.'}))
    assert created.id is not None
    updated = svc.update(created.id, LoadBalancerUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_load_balancers_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(LoadBalancerCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        LoadBalancerBulkCreate(items=[LoadBalancerCreate(**{'name': 'Load Balancers Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Load Balancers.'}), LoadBalancerCreate(**{'name': 'Load Balancers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Load Balancers.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
