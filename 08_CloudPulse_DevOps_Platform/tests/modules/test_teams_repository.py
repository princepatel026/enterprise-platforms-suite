"""SQLite repository integration tests for Service Teams."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.teams import ServiceOwner
from app.infrastructure.repositories.teams import SQLiteServiceOwnerRepository


def _make_repo(tmp_path) -> SQLiteServiceOwnerRepository:
    return SQLiteServiceOwnerRepository(DatabaseManager(tmp_path / "teams.db"))


def test_teams_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ServiceOwner(**{'name': 'Service Teams Record Alpha', 'category': 'org', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Service Teams.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Service Teams Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_teams_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ServiceOwner(**{'name': 'Service Teams Record Alpha', 'category': 'org', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Service Teams.'}), ServiceOwner(**{'name': 'Service Teams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Service Teams.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='servi')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
