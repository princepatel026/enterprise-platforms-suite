"""Application service tests for Phishing Reports."""
from __future__ import annotations

import pytest

from app.application.schemas.phishing import (
    PhishReportBulkCreate,
    PhishReportCreate,
    PhishReportUpdate,
)
from app.application.services.phishing import PhishReportService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.phishing import SQLitePhishReportRepository


def _make_service(tmp_path) -> tuple[PhishReportService, EventBus]:
    repo = SQLitePhishReportRepository(DatabaseManager(tmp_path / "phishing_svc.db"))
    bus = EventBus()
    return PhishReportService(repo=repo, event_bus=bus), bus


def test_phishing_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PhishReportCreate(**{'name': 'Phishing Reports Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Phishing Reports.'}))
    assert created.id is not None
    updated = svc.update(created.id, PhishReportUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_phishing_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PhishReportCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PhishReportBulkCreate(items=[PhishReportCreate(**{'name': 'Phishing Reports Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Phishing Reports.'}), PhishReportCreate(**{'name': 'Phishing Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Phishing Reports.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
