"""SQLite repository integration tests for Allergies."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.allergies import AllergyRecord
from app.infrastructure.repositories.allergies import SQLiteAllergyRecordRepository


def _make_repo(tmp_path) -> SQLiteAllergyRecordRepository:
    return SQLiteAllergyRecordRepository(DatabaseManager(tmp_path / "allergies.db"))


def test_allergies_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(AllergyRecord(**{'name': 'Allergies Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Allergies.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Allergies Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_allergies_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([AllergyRecord(**{'name': 'Allergies Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Allergies.'}), AllergyRecord(**{'name': 'Allergies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Allergies.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='aller')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
