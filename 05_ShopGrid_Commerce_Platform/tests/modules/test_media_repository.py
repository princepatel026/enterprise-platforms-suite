"""SQLite repository integration tests for Media Assets."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.media import ProductMedia
from app.infrastructure.repositories.media import SQLiteProductMediaRepository


def _make_repo(tmp_path) -> SQLiteProductMediaRepository:
    return SQLiteProductMediaRepository(DatabaseManager(tmp_path / "media.db"))


def test_media_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ProductMedia(**{'name': 'Media Assets Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Media Assets.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Media Assets Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_media_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ProductMedia(**{'name': 'Media Assets Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Media Assets.'}), ProductMedia(**{'name': 'Media Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Media Assets.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='media')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
