"""Application service tests for Commissions."""
from __future__ import annotations

import pytest

from app.application.schemas.commissions import (
    VendorPayoutBulkCreate,
    VendorPayoutCreate,
    VendorPayoutUpdate,
)
from app.application.services.commissions import VendorPayoutService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.commissions import SQLiteVendorPayoutRepository


def _make_service(tmp_path) -> tuple[VendorPayoutService, EventBus]:
    repo = SQLiteVendorPayoutRepository(DatabaseManager(tmp_path / "commissions_svc.db"))
    bus = EventBus()
    return VendorPayoutService(repo=repo, event_bus=bus), bus


def test_commissions_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(VendorPayoutCreate(**{'name': 'Commissions Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Commissions.'}))
    assert created.id is not None
    updated = svc.update(created.id, VendorPayoutUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_commissions_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(VendorPayoutCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        VendorPayoutBulkCreate(items=[VendorPayoutCreate(**{'name': 'Commissions Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Commissions.'}), VendorPayoutCreate(**{'name': 'Commissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Commissions.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
