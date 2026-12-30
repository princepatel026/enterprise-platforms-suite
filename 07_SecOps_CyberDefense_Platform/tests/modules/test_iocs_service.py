"""Application service tests for IOC Feeds."""
from __future__ import annotations

import pytest

from app.application.schemas.iocs import (
    IndicatorIocBulkCreate,
    IndicatorIocCreate,
    IndicatorIocUpdate,
)
from app.application.services.iocs import IndicatorIocService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.iocs import SQLiteIndicatorIocRepository


def _make_service(tmp_path) -> tuple[IndicatorIocService, EventBus]:
    repo = SQLiteIndicatorIocRepository(DatabaseManager(tmp_path / "iocs_svc.db"))
    bus = EventBus()
    return IndicatorIocService(repo=repo, event_bus=bus), bus


def test_iocs_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(IndicatorIocCreate(**{'name': 'IOC Feeds Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for IOC Feeds.'}))
    assert created.id is not None
    updated = svc.update(created.id, IndicatorIocUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_iocs_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(IndicatorIocCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        IndicatorIocBulkCreate(items=[IndicatorIocCreate(**{'name': 'IOC Feeds Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for IOC Feeds.'}), IndicatorIocCreate(**{'name': 'IOC Feeds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for IOC Feeds.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
