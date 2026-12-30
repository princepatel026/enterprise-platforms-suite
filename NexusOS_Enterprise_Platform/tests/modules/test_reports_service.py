"""Application service tests for Reports Engine."""
from __future__ import annotations

import pytest

from app.application.schemas.reports import (
    ReportSpecBulkCreate,
    ReportSpecCreate,
    ReportSpecUpdate,
)
from app.application.services.reports import ReportSpecService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.reports import SQLiteReportSpecRepository


def _make_service(tmp_path) -> tuple[ReportSpecService, EventBus]:
    repo = SQLiteReportSpecRepository(DatabaseManager(tmp_path / "reports_svc.db"))
    bus = EventBus()
    return ReportSpecService(repo=repo, event_bus=bus), bus


def test_reports_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ReportSpecCreate(**{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'}))
    assert created.id is not None
    updated = svc.update(created.id, ReportSpecUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.rows_generated == created.rows_generated + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_reports_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ReportSpecCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ReportSpecBulkCreate(items=[ReportSpecCreate(**{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'}), ReportSpecCreate(**{'name': 'Monthly Burn Report', 'category': 'finance', 'status': 'scheduled', 'rows_generated': 85, 'run_count': 4, 'schedule_days': 30, 'priority': 2, 'notes': 'Expenses + Subscriptions'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
