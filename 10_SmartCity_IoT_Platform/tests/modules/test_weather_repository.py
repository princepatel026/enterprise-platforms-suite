"""SQLite repository integration tests for Weather Nodes."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.weather import WeatherNode
from app.infrastructure.repositories.weather import SQLiteWeatherNodeRepository


def _make_repo(tmp_path) -> SQLiteWeatherNodeRepository:
    return SQLiteWeatherNodeRepository(DatabaseManager(tmp_path / "weather.db"))


def test_weather_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(WeatherNode(**{'name': 'Weather Nodes Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Weather Nodes.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Weather Nodes Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_weather_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([WeatherNode(**{'name': 'Weather Nodes Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Weather Nodes.'}), WeatherNode(**{'name': 'Weather Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Weather Nodes.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='weath')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
