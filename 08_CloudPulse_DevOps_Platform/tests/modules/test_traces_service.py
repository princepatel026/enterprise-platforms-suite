"""Application service tests for Tracing."""
from __future__ import annotations

import pytest

from app.application.schemas.traces import (
    TraceSpanBulkCreate,
    TraceSpanCreate,
    TraceSpanUpdate,
)
from app.application.services.traces import TraceSpanService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.traces import SQLiteTraceSpanRepository


def _make_service(tmp_path) -> tuple[TraceSpanService, EventBus]:
    repo = SQLiteTraceSpanRepository(DatabaseManager(tmp_path / "traces_svc.db"))
    bus = EventBus()
    return TraceSpanService(repo=repo, event_bus=bus), bus


def test_traces_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(TraceSpanCreate(**{'name': 'Tracing Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Tracing.'}))
    assert created.id is not None
    updated = svc.update(created.id, TraceSpanUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_traces_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(TraceSpanCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        TraceSpanBulkCreate(items=[TraceSpanCreate(**{'name': 'Tracing Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Tracing.'}), TraceSpanCreate(**{'name': 'Tracing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Tracing.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
