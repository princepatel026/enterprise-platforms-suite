"""SQLite repository integration tests for Shelters."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.shelters import PublicShelter
from app.infrastructure.repositories.shelters import SQLitePublicShelterRepository


def _make_repo(tmp_path) -> SQLitePublicShelterRepository:
    return SQLitePublicShelterRepository(DatabaseManager(tmp_path / "shelters.db"))


def test_shelters_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PublicShelter(**{'name': 'Shelters Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Shelters.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Shelters Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_shelters_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PublicShelter(**{'name': 'Shelters Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Shelters.'}), PublicShelter(**{'name': 'Shelters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Shelters.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='shelt')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
