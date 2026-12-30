"""SQLite repository integration tests for Config Maps."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.config_maps import ConfigEntry
from app.infrastructure.repositories.config_maps import SQLiteConfigEntryRepository


def _make_repo(tmp_path) -> SQLiteConfigEntryRepository:
    return SQLiteConfigEntryRepository(DatabaseManager(tmp_path / "config_maps.db"))


def test_config_maps_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ConfigEntry(**{'name': 'Config Maps Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Config Maps.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Config Maps Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_config_maps_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ConfigEntry(**{'name': 'Config Maps Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Config Maps.'}), ConfigEntry(**{'name': 'Config Maps Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Config Maps.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='confi')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
