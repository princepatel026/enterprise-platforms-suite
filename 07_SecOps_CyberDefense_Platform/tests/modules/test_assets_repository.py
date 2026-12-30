"""SQLite repository integration tests for Host Assets."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.assets import ProtectedHost
from app.infrastructure.repositories.assets import SQLiteProtectedHostRepository


def _make_repo(tmp_path) -> SQLiteProtectedHostRepository:
    return SQLiteProtectedHostRepository(DatabaseManager(tmp_path / "assets.db"))


def test_assets_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ProtectedHost(**{'name': 'Host Assets Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Host Assets.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Host Assets Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_assets_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ProtectedHost(**{'name': 'Host Assets Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Host Assets.'}), ProtectedHost(**{'name': 'Host Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Host Assets.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='host ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
