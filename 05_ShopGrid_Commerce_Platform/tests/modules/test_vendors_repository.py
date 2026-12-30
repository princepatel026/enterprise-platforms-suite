"""SQLite repository integration tests for Vendors."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.vendors import VendorAccount
from app.infrastructure.repositories.vendors import SQLiteVendorAccountRepository


def _make_repo(tmp_path) -> SQLiteVendorAccountRepository:
    return SQLiteVendorAccountRepository(DatabaseManager(tmp_path / "vendors.db"))


def test_vendors_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(VendorAccount(**{'name': 'Vendors Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Vendors.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Vendors Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_vendors_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([VendorAccount(**{'name': 'Vendors Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Vendors.'}), VendorAccount(**{'name': 'Vendors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Vendors.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='vendo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
