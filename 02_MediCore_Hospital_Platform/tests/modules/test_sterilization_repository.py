"""SQLite repository integration tests for Sterilization."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.sterilization import SterileBatch
from app.infrastructure.repositories.sterilization import SQLiteSterileBatchRepository


def _make_repo(tmp_path) -> SQLiteSterileBatchRepository:
    return SQLiteSterileBatchRepository(DatabaseManager(tmp_path / "sterilization.db"))


def test_sterilization_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SterileBatch(**{'name': 'Sterilization Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Sterilization.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Sterilization Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_sterilization_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SterileBatch(**{'name': 'Sterilization Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Sterilization.'}), SterileBatch(**{'name': 'Sterilization Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Sterilization.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='steri')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
