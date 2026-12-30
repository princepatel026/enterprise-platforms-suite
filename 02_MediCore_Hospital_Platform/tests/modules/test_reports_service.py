"""Application service tests for Clinical Reports."""
from __future__ import annotations

import pytest

from app.application.schemas.reports import (
    ClinicalReportBulkCreate,
    ClinicalReportCreate,
    ClinicalReportUpdate,
)
from app.application.services.reports import ClinicalReportService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.reports import SQLiteClinicalReportRepository


def _make_service(tmp_path) -> tuple[ClinicalReportService, EventBus]:
    repo = SQLiteClinicalReportRepository(DatabaseManager(tmp_path / "reports_svc.db"))
    bus = EventBus()
    return ClinicalReportService(repo=repo, event_bus=bus), bus


def test_reports_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ClinicalReportCreate(**{'name': 'Clinical Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Clinical Reports.'}))
    assert created.id is not None
    updated = svc.update(created.id, ClinicalReportUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_reports_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ClinicalReportCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ClinicalReportBulkCreate(items=[ClinicalReportCreate(**{'name': 'Clinical Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Clinical Reports.'}), ClinicalReportCreate(**{'name': 'Clinical Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for Clinical Reports.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
