"""SQLite repository integration tests for City Permits."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.permits import CityPermit
from app.infrastructure.repositories.permits import SQLiteCityPermitRepository


def _make_repo(tmp_path) -> SQLiteCityPermitRepository:
    return SQLiteCityPermitRepository(DatabaseManager(tmp_path / "permits.db"))


def test_permits_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CityPermit(**{'name': 'City Permits Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for City Permits.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'City Permits Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_permits_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CityPermit(**{'name': 'City Permits Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for City Permits.'}), CityPermit(**{'name': 'City Permits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for City Permits.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='city ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
