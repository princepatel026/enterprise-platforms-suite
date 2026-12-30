"""Application service tests for DNS Auditing."""
from __future__ import annotations

import pytest

from app.application.schemas.dns_records import (
    DnsAuditItemBulkCreate,
    DnsAuditItemCreate,
    DnsAuditItemUpdate,
)
from app.application.services.dns_records import DnsAuditItemService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.dns_records import SQLiteDnsAuditItemRepository


def _make_service(tmp_path) -> tuple[DnsAuditItemService, EventBus]:
    repo = SQLiteDnsAuditItemRepository(DatabaseManager(tmp_path / "dns_records_svc.db"))
    bus = EventBus()
    return DnsAuditItemService(repo=repo, event_bus=bus), bus


def test_dns_records_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(DnsAuditItemCreate(**{'name': 'DNS Auditing Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for DNS Auditing.'}))
    assert created.id is not None
    updated = svc.update(created.id, DnsAuditItemUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_dns_records_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(DnsAuditItemCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        DnsAuditItemBulkCreate(items=[DnsAuditItemCreate(**{'name': 'DNS Auditing Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for DNS Auditing.'}), DnsAuditItemCreate(**{'name': 'DNS Auditing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for DNS Auditing.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
