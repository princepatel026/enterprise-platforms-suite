"""SQLite repository integration tests for Power Grid."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.power_grid import GridSubstation
from app.infrastructure.repositories.power_grid import SQLiteGridSubstationRepository


def _make_repo(tmp_path) -> SQLiteGridSubstationRepository:
    return SQLiteGridSubstationRepository(DatabaseManager(tmp_path / "power_grid.db"))


def test_power_grid_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(GridSubstation(**{'name': 'Power Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Power Grid.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Power Grid Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_power_grid_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([GridSubstation(**{'name': 'Power Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Power Grid.'}), GridSubstation(**{'name': 'Power Grid Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Power Grid.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='power')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
