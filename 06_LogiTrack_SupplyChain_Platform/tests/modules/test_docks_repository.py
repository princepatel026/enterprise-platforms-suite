"""SQLite repository integration tests for Loading Docks."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.docks import LoadingDock
from app.infrastructure.repositories.docks import SQLiteLoadingDockRepository


def _make_repo(tmp_path) -> SQLiteLoadingDockRepository:
    return SQLiteLoadingDockRepository(DatabaseManager(tmp_path / "docks.db"))


def test_docks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(LoadingDock(**{'name': 'Loading Docks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Loading Docks.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Loading Docks Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_docks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([LoadingDock(**{'name': 'Loading Docks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Loading Docks.'}), LoadingDock(**{'name': 'Loading Docks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Loading Docks.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='loadi')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
