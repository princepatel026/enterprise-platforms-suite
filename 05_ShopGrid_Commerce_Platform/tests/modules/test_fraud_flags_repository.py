"""SQLite repository integration tests for Fraud Flags."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.fraud_flags import FraudReview
from app.infrastructure.repositories.fraud_flags import SQLiteFraudReviewRepository


def _make_repo(tmp_path) -> SQLiteFraudReviewRepository:
    return SQLiteFraudReviewRepository(DatabaseManager(tmp_path / "fraud_flags.db"))


def test_fraud_flags_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(FraudReview(**{'name': 'Fraud Flags Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Fraud Flags.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Fraud Flags Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_fraud_flags_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([FraudReview(**{'name': 'Fraud Flags Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Fraud Flags.'}), FraudReview(**{'name': 'Fraud Flags Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Fraud Flags.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='fraud')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
