"""SQLite repository integration tests for Merchants."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.merchants import MerchantProfile
from app.infrastructure.repositories.merchants import SQLiteMerchantProfileRepository


def _make_repo(tmp_path) -> SQLiteMerchantProfileRepository:
    return SQLiteMerchantProfileRepository(DatabaseManager(tmp_path / "merchants.db"))


def test_merchants_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(MerchantProfile(**{'name': 'Merchants Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Merchants.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Merchants Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_merchants_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([MerchantProfile(**{'name': 'Merchants Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Merchants.'}), MerchantProfile(**{'name': 'Merchants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Merchants.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='merch')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
