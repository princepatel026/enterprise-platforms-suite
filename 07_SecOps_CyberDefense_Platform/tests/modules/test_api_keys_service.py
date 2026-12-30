"""Application service tests for API Key Audits."""
from __future__ import annotations

import pytest

from app.application.schemas.api_keys import (
    ApiKeyAuditBulkCreate,
    ApiKeyAuditCreate,
    ApiKeyAuditUpdate,
)
from app.application.services.api_keys import ApiKeyAuditService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.api_keys import SQLiteApiKeyAuditRepository


def _make_service(tmp_path) -> tuple[ApiKeyAuditService, EventBus]:
    repo = SQLiteApiKeyAuditRepository(DatabaseManager(tmp_path / "api_keys_svc.db"))
    bus = EventBus()
    return ApiKeyAuditService(repo=repo, event_bus=bus), bus


def test_api_keys_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ApiKeyAuditCreate(**{'name': 'API Key Audits Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for API Key Audits.'}))
    assert created.id is not None
    updated = svc.update(created.id, ApiKeyAuditUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_api_keys_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ApiKeyAuditCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ApiKeyAuditBulkCreate(items=[ApiKeyAuditCreate(**{'name': 'API Key Audits Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for API Key Audits.'}), ApiKeyAuditCreate(**{'name': 'API Key Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for API Key Audits.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
