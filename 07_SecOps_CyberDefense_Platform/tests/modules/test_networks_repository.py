"""SQLite repository integration tests for Network Zones."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.networks import NetworkZone
from app.infrastructure.repositories.networks import SQLiteNetworkZoneRepository


def _make_repo(tmp_path) -> SQLiteNetworkZoneRepository:
    return SQLiteNetworkZoneRepository(DatabaseManager(tmp_path / "networks.db"))


def test_networks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(NetworkZone(**{'name': 'Network Zones Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Network Zones.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Network Zones Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_networks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([NetworkZone(**{'name': 'Network Zones Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Network Zones.'}), NetworkZone(**{'name': 'Network Zones Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Network Zones.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='netwo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
