"""SQLite repository integration tests for Asset Registry."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.assets import DigitalAsset
from app.infrastructure.repositories.assets import SQLiteDigitalAssetRepository


def _make_repo(tmp_path) -> SQLiteDigitalAssetRepository:
    return SQLiteDigitalAssetRepository(DatabaseManager(tmp_path / "assets.db"))


def test_assets_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(DigitalAsset(**{'name': 'Brand Kit 2026.zip', 'category': 'design', 'status': 'active', 'size_kb': 4200, 'downloads': 19, 'max_size_kb': 10240, 'priority': 2, 'notes': 'Logos and palette'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Brand Kit 2026.zip'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_assets_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([DigitalAsset(**{'name': 'Brand Kit 2026.zip', 'category': 'design', 'status': 'active', 'size_kb': 4200, 'downloads': 19, 'max_size_kb': 10240, 'priority': 2, 'notes': 'Logos and palette'}), DigitalAsset(**{'name': 'Architecture Diagram.svg', 'category': 'docs', 'status': 'locked', 'size_kb': 180, 'downloads': 44, 'max_size_kb': 2048, 'priority': 1, 'notes': 'v1.0 approved'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='brand')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
