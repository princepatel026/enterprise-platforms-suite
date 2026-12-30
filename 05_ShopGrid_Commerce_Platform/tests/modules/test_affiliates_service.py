"""Application service tests for Affiliates."""
from __future__ import annotations

import pytest

from app.application.schemas.affiliates import (
    AffiliateLinkBulkCreate,
    AffiliateLinkCreate,
    AffiliateLinkUpdate,
)
from app.application.services.affiliates import AffiliateLinkService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.affiliates import SQLiteAffiliateLinkRepository


def _make_service(tmp_path) -> tuple[AffiliateLinkService, EventBus]:
    repo = SQLiteAffiliateLinkRepository(DatabaseManager(tmp_path / "affiliates_svc.db"))
    bus = EventBus()
    return AffiliateLinkService(repo=repo, event_bus=bus), bus


def test_affiliates_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AffiliateLinkCreate(**{'name': 'Affiliates Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Affiliates.'}))
    assert created.id is not None
    updated = svc.update(created.id, AffiliateLinkUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_affiliates_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AffiliateLinkCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AffiliateLinkBulkCreate(items=[AffiliateLinkCreate(**{'name': 'Affiliates Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Affiliates.'}), AffiliateLinkCreate(**{'name': 'Affiliates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Affiliates.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
