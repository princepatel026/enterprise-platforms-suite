"""Application service tests for OKRs & Goals."""
from __future__ import annotations

import pytest

from app.application.schemas.goals import (
    PerfGoalBulkCreate,
    PerfGoalCreate,
    PerfGoalUpdate,
)
from app.application.services.goals import PerfGoalService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.goals import SQLitePerfGoalRepository


def _make_service(tmp_path) -> tuple[PerfGoalService, EventBus]:
    repo = SQLitePerfGoalRepository(DatabaseManager(tmp_path / "goals_svc.db"))
    bus = EventBus()
    return PerfGoalService(repo=repo, event_bus=bus), bus


def test_goals_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PerfGoalCreate(**{'name': 'OKRs & Goals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for OKRs & Goals.'}))
    assert created.id is not None
    updated = svc.update(created.id, PerfGoalUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_goals_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PerfGoalCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PerfGoalBulkCreate(items=[PerfGoalCreate(**{'name': 'OKRs & Goals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for OKRs & Goals.'}), PerfGoalCreate(**{'name': 'OKRs & Goals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for OKRs & Goals.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
