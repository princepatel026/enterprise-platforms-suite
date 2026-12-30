"""SQLite repository integration tests for KYC Verification."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.kyc_cases import KycCase
from app.infrastructure.repositories.kyc_cases import SQLiteKycCaseRepository


def _make_repo(tmp_path) -> SQLiteKycCaseRepository:
    return SQLiteKycCaseRepository(DatabaseManager(tmp_path / "kyc_cases.db"))


def test_kyc_cases_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(KycCase(**{'name': 'KYC Verification Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for KYC Verification.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'KYC Verification Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_kyc_cases_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([KycCase(**{'name': 'KYC Verification Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for KYC Verification.'}), KycCase(**{'name': 'KYC Verification Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for KYC Verification.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='kyc v')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
