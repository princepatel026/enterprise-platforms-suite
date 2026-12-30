"""SQLite repository integration tests for Insurance Claims."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.insurance import InsuranceClaim
from app.infrastructure.repositories.insurance import SQLiteInsuranceClaimRepository


def _make_repo(tmp_path) -> SQLiteInsuranceClaimRepository:
    return SQLiteInsuranceClaimRepository(DatabaseManager(tmp_path / "insurance.db"))


def test_insurance_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(InsuranceClaim(**{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Insurance Claims Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_insurance_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([InsuranceClaim(**{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'}), InsuranceClaim(**{'name': 'Insurance Claims Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Insurance Claims.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='insur')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
