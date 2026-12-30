"""SQLite repository integration tests for Edge Gateways."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.gateways import EdgeGateway
from app.infrastructure.repositories.gateways import SQLiteEdgeGatewayRepository


def _make_repo(tmp_path) -> SQLiteEdgeGatewayRepository:
    return SQLiteEdgeGatewayRepository(DatabaseManager(tmp_path / "gateways.db"))


def test_gateways_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(EdgeGateway(**{'name': 'Edge Gateways Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Edge Gateways.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Edge Gateways Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_gateways_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([EdgeGateway(**{'name': 'Edge Gateways Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Edge Gateways.'}), EdgeGateway(**{'name': 'Edge Gateways Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Edge Gateways.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='edge ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
