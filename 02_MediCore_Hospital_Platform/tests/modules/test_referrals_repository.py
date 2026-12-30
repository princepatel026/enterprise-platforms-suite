"""SQLite repository integration tests for Referrals."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.referrals import ReferralCase
from app.infrastructure.repositories.referrals import SQLiteReferralCaseRepository


def _make_repo(tmp_path) -> SQLiteReferralCaseRepository:
    return SQLiteReferralCaseRepository(DatabaseManager(tmp_path / "referrals.db"))


def test_referrals_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ReferralCase(**{'name': 'Referrals Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Referrals.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Referrals Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_referrals_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ReferralCase(**{'name': 'Referrals Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Referrals.'}), ReferralCase(**{'name': 'Referrals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Referrals.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='refer')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
