"""SQLite repository integration tests for Vendor Bills."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.bills import VendorBill
from app.infrastructure.repositories.bills import SQLiteVendorBillRepository


def _make_repo(tmp_path) -> SQLiteVendorBillRepository:
    return SQLiteVendorBillRepository(DatabaseManager(tmp_path / "bills.db"))


def test_bills_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(VendorBill(**{'name': 'Vendor Bills Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Vendor Bills.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Vendor Bills Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_bills_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([VendorBill(**{'name': 'Vendor Bills Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Vendor Bills.'}), VendorBill(**{'name': 'Vendor Bills Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Vendor Bills.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='vendo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
