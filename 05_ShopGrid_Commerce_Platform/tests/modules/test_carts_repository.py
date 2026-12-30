"""SQLite repository integration tests for Carts."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.carts import ShoppingCart
from app.infrastructure.repositories.carts import SQLiteShoppingCartRepository


def _make_repo(tmp_path) -> SQLiteShoppingCartRepository:
    return SQLiteShoppingCartRepository(DatabaseManager(tmp_path / "carts.db"))


def test_carts_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ShoppingCart(**{'name': 'Carts Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Carts.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Carts Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_carts_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ShoppingCart(**{'name': 'Carts Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Carts.'}), ShoppingCart(**{'name': 'Carts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Carts.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='carts')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
