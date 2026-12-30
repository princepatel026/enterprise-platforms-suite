"""SQLite repository integration tests for Pharmacy Stock."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.pharmacy_stock import PharmacyItem
from app.infrastructure.repositories.pharmacy_stock import SQLitePharmacyItemRepository


def _make_repo(tmp_path) -> SQLitePharmacyItemRepository:
    return SQLitePharmacyItemRepository(DatabaseManager(tmp_path / "pharmacy_stock.db"))


def test_pharmacy_stock_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PharmacyItem(**{'name': 'Pharmacy Stock Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Pharmacy Stock.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Pharmacy Stock Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_pharmacy_stock_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PharmacyItem(**{'name': 'Pharmacy Stock Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Pharmacy Stock.'}), PharmacyItem(**{'name': 'Pharmacy Stock Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Pharmacy Stock.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='pharm')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
