"""Application service tests for CI/CD Pipelines."""
from __future__ import annotations

import pytest

from app.application.schemas.pipelines import (
    CiPipelineBulkCreate,
    CiPipelineCreate,
    CiPipelineUpdate,
)
from app.application.services.pipelines import CiPipelineService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.pipelines import SQLiteCiPipelineRepository


def _make_service(tmp_path) -> tuple[CiPipelineService, EventBus]:
    repo = SQLiteCiPipelineRepository(DatabaseManager(tmp_path / "pipelines_svc.db"))
    bus = EventBus()
    return CiPipelineService(repo=repo, event_bus=bus), bus


def test_pipelines_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CiPipelineCreate(**{'name': 'CI/CD Pipelines Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for CI/CD Pipelines.'}))
    assert created.id is not None
    updated = svc.update(created.id, CiPipelineUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_pipelines_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CiPipelineCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CiPipelineBulkCreate(items=[CiPipelineCreate(**{'name': 'CI/CD Pipelines Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for CI/CD Pipelines.'}), CiPipelineCreate(**{'name': 'CI/CD Pipelines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for CI/CD Pipelines.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
