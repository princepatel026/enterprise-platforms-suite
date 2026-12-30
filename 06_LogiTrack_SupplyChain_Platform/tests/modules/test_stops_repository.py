"""SQLite repository integration tests for Route Stops."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.stops import RouteStop
from app.infrastructure.repositories.stops import SQLiteRouteStopRepository


def _make_repo(tmp_path) -> SQLiteRouteStopRepository:
    return SQLiteRouteStopRepository(DatabaseManager(tmp_path / "stops.db"))


def test_stops_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RouteStop(**{'name': 'Route Stops Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Route Stops.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Route Stops Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_stops_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RouteStop(**{'name': 'Route Stops Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Route Stops.'}), RouteStop(**{'name': 'Route Stops Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Route Stops.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='route')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
