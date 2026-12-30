"""SQLite repository integration tests for Bulletins."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.notices import SecBulletin
from app.infrastructure.repositories.notices import SQLiteSecBulletinRepository


def _make_repo(tmp_path) -> SQLiteSecBulletinRepository:
    return SQLiteSecBulletinRepository(DatabaseManager(tmp_path / "notices.db"))


def test_notices_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SecBulletin(**{'name': 'Bulletins Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Bulletins.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Bulletins Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_notices_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SecBulletin(**{'name': 'Bulletins Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Bulletins.'}), SecBulletin(**{'name': 'Bulletins Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Bulletins.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='bulle')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
