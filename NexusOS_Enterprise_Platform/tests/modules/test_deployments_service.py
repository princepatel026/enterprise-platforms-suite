"""Application service tests for Deployment Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.deployments import (
    DeploymentLogBulkCreate,
    DeploymentLogCreate,
    DeploymentLogUpdate,
)
from app.application.services.deployments import DeploymentLogService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.deployments import SQLiteDeploymentLogRepository


def _make_service(tmp_path) -> tuple[DeploymentLogService, EventBus]:
    repo = SQLiteDeploymentLogRepository(DatabaseManager(tmp_path / "deployments_svc.db"))
    bus = EventBus()
    return DeploymentLogService(repo=repo, event_bus=bus), bus


def test_deployments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(DeploymentLogCreate(**{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'}))
    assert created.id is not None
    updated = svc.update(created.id, DeploymentLogUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.duration_seconds == created.duration_seconds + 5
    svc.transition_status(created.id, 'rolled_back')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_deployments_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(DeploymentLogCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        DeploymentLogBulkCreate(items=[DeploymentLogCreate(**{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'}), DeploymentLogCreate(**{'name': 'Staging Hotfix', 'category': 'staging', 'status': 'queued', 'duration_seconds': 0, 'services_updated': 1, 'target_seconds': 60, 'priority': 2, 'notes': 'Fix CSV header escaping'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
