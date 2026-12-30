"""SQLite repository integration tests for Water Grid."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.water_grid import WaterMeter
from app.infrastructure.repositories.water_grid import SQLiteWaterMeterRepository


def _make_repo(tmp_path) -> SQLiteWaterMeterRepository:
    return SQLiteWaterMeterRepository(DatabaseManager(tmp_path / "water_grid.db"))


def test_water_grid_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(WaterMeter(**{'name': 'Water Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Water Grid.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Water Grid Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_water_grid_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([WaterMeter(**{'name': 'Water Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Water Grid.'}), WaterMeter(**{'name': 'Water Grid Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Water Grid.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='water')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
