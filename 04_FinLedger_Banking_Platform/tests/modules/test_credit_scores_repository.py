"""SQLite repository integration tests for Credit Checks."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.credit_scores import CreditCheck
from app.infrastructure.repositories.credit_scores import SQLiteCreditCheckRepository


def _make_repo(tmp_path) -> SQLiteCreditCheckRepository:
    return SQLiteCreditCheckRepository(DatabaseManager(tmp_path / "credit_scores.db"))


def test_credit_scores_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CreditCheck(**{'name': 'Credit Checks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Credit Checks.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Credit Checks Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_credit_scores_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CreditCheck(**{'name': 'Credit Checks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Credit Checks.'}), CreditCheck(**{'name': 'Credit Checks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Credit Checks.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='credi')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
