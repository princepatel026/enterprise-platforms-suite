"""SQLite repository integration tests for Solar Arrays."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.solar_farms import SolarArray
from app.infrastructure.repositories.solar_farms import SQLiteSolarArrayRepository


def _make_repo(tmp_path) -> SQLiteSolarArrayRepository:
    return SQLiteSolarArrayRepository(DatabaseManager(tmp_path / "solar_farms.db"))


def test_solar_farms_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SolarArray(**{'name': 'Solar Arrays Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Solar Arrays.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Solar Arrays Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_solar_farms_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SolarArray(**{'name': 'Solar Arrays Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Solar Arrays.'}), SolarArray(**{'name': 'Solar Arrays Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Solar Arrays.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='solar')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
