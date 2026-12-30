"""Application service tests for Coupons."""
from __future__ import annotations

import pytest

from app.application.schemas.coupons import (
    CouponCodeBulkCreate,
    CouponCodeCreate,
    CouponCodeUpdate,
)
from app.application.services.coupons import CouponCodeService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.coupons import SQLiteCouponCodeRepository


def _make_service(tmp_path) -> tuple[CouponCodeService, EventBus]:
    repo = SQLiteCouponCodeRepository(DatabaseManager(tmp_path / "coupons_svc.db"))
    bus = EventBus()
    return CouponCodeService(repo=repo, event_bus=bus), bus


def test_coupons_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CouponCodeCreate(**{'name': 'Coupons Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Coupons.'}))
    assert created.id is not None
    updated = svc.update(created.id, CouponCodeUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_coupons_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CouponCodeCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CouponCodeBulkCreate(items=[CouponCodeCreate(**{'name': 'Coupons Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Coupons.'}), CouponCodeCreate(**{'name': 'Coupons Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Coupons.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
