"""SQLite repository integration tests for Bike Sharing."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.bike_shares import BikeDock
from app.infrastructure.repositories.bike_shares import SQLiteBikeDockRepository


def _make_repo(tmp_path) -> SQLiteBikeDockRepository:
    return SQLiteBikeDockRepository(DatabaseManager(tmp_path / "bike_shares.db"))


def test_bike_shares_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(BikeDock(**{'name': 'Bike Sharing Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Bike Sharing.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Bike Sharing Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_bike_shares_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([BikeDock(**{'name': 'Bike Sharing Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Bike Sharing.'}), BikeDock(**{'name': 'Bike Sharing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Bike Sharing.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='bike ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
