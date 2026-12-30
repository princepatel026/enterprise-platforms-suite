"""Application service tests for Power Grid."""
from __future__ import annotations

import pytest

from app.application.schemas.power_grid import (
    GridSubstationBulkCreate,
    GridSubstationCreate,
    GridSubstationUpdate,
)
from app.application.services.power_grid import GridSubstationService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.power_grid import SQLiteGridSubstationRepository


def _make_service(tmp_path) -> tuple[GridSubstationService, EventBus]:
    repo = SQLiteGridSubstationRepository(DatabaseManager(tmp_path / "power_grid_svc.db"))
    bus = EventBus()
    return GridSubstationService(repo=repo, event_bus=bus), bus


def test_power_grid_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(GridSubstationCreate(**{'name': 'Power Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Power Grid.'}))
    assert created.id is not None
    updated = svc.update(created.id, GridSubstationUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_power_grid_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(GridSubstationCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        GridSubstationBulkCreate(items=[GridSubstationCreate(**{'name': 'Power Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Power Grid.'}), GridSubstationCreate(**{'name': 'Power Grid Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Power Grid.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
