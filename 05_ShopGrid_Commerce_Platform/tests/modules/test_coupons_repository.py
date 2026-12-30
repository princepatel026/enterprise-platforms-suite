"""SQLite repository integration tests for Coupons."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.coupons import CouponCode
from app.infrastructure.repositories.coupons import SQLiteCouponCodeRepository


def _make_repo(tmp_path) -> SQLiteCouponCodeRepository:
    return SQLiteCouponCodeRepository(DatabaseManager(tmp_path / "coupons.db"))


def test_coupons_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CouponCode(**{'name': 'Coupons Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Coupons.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Coupons Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_coupons_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CouponCode(**{'name': 'Coupons Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Coupons.'}), CouponCode(**{'name': 'Coupons Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Coupons.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='coupo')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
