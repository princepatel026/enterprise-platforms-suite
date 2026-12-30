"""SQLite repository integration tests for Blood Bank."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.blood_bank import BloodUnit
from app.infrastructure.repositories.blood_bank import SQLiteBloodUnitRepository


def _make_repo(tmp_path) -> SQLiteBloodUnitRepository:
    return SQLiteBloodUnitRepository(DatabaseManager(tmp_path / "blood_bank.db"))


def test_blood_bank_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(BloodUnit(**{'name': 'Blood Bank Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Blood Bank.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Blood Bank Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_blood_bank_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([BloodUnit(**{'name': 'Blood Bank Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Blood Bank.'}), BloodUnit(**{'name': 'Blood Bank Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Blood Bank.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='blood')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
