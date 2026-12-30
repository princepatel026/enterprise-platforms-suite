"""SQLite repository integration tests for Endpoints."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.endpoints import EndpointAgent
from app.infrastructure.repositories.endpoints import SQLiteEndpointAgentRepository


def _make_repo(tmp_path) -> SQLiteEndpointAgentRepository:
    return SQLiteEndpointAgentRepository(DatabaseManager(tmp_path / "endpoints.db"))


def test_endpoints_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(EndpointAgent(**{'name': 'Endpoints Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Endpoints.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Endpoints Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_endpoints_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([EndpointAgent(**{'name': 'Endpoints Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Endpoints.'}), EndpointAgent(**{'name': 'Endpoints Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Endpoints.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='endpo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
