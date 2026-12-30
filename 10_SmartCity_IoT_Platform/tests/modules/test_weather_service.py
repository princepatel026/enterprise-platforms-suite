"""Application service tests for Weather Nodes."""
from __future__ import annotations

import pytest

from app.application.schemas.weather import (
    WeatherNodeBulkCreate,
    WeatherNodeCreate,
    WeatherNodeUpdate,
)
from app.application.services.weather import WeatherNodeService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.weather import SQLiteWeatherNodeRepository


def _make_service(tmp_path) -> tuple[WeatherNodeService, EventBus]:
    repo = SQLiteWeatherNodeRepository(DatabaseManager(tmp_path / "weather_svc.db"))
    bus = EventBus()
    return WeatherNodeService(repo=repo, event_bus=bus), bus


def test_weather_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(WeatherNodeCreate(**{'name': 'Weather Nodes Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Weather Nodes.'}))
    assert created.id is not None
    updated = svc.update(created.id, WeatherNodeUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_weather_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(WeatherNodeCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        WeatherNodeBulkCreate(items=[WeatherNodeCreate(**{'name': 'Weather Nodes Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Weather Nodes.'}), WeatherNodeCreate(**{'name': 'Weather Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Weather Nodes.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
