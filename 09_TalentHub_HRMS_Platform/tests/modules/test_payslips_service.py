"""Application service tests for Payslips."""
from __future__ import annotations

import pytest

from app.application.schemas.payslips import (
    PayslipRecordBulkCreate,
    PayslipRecordCreate,
    PayslipRecordUpdate,
)
from app.application.services.payslips import PayslipRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.payslips import SQLitePayslipRecordRepository


def _make_service(tmp_path) -> tuple[PayslipRecordService, EventBus]:
    repo = SQLitePayslipRecordRepository(DatabaseManager(tmp_path / "payslips_svc.db"))
    bus = EventBus()
    return PayslipRecordService(repo=repo, event_bus=bus), bus


def test_payslips_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PayslipRecordCreate(**{'name': 'Payslips Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Payslips.'}))
    assert created.id is not None
    updated = svc.update(created.id, PayslipRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_payslips_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PayslipRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PayslipRecordBulkCreate(items=[PayslipRecordCreate(**{'name': 'Payslips Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Payslips.'}), PayslipRecordCreate(**{'name': 'Payslips Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Payslips.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
