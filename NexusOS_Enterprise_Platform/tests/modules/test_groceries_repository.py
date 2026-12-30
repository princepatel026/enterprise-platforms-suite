"""SQLite repository integration tests for Grocery List."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.groceries import GroceryItem
from app.infrastructure.repositories.groceries import SQLiteGroceryItemRepository


def _make_repo(tmp_path) -> SQLiteGroceryItemRepository:
    return SQLiteGroceryItemRepository(DatabaseManager(tmp_path / "groceries.db"))


def test_groceries_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(GroceryItem(**{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Rolled Oats'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_groceries_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([GroceryItem(**{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'}), GroceryItem(**{'name': 'Olive Oil', 'category': 'cooking', 'status': 'bought', 'quantity': 1, 'est_cost_cents': 1200, 'target_quantity': 1, 'priority': 3, 'notes': 'Extra virgin'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='needed')
    assert len(filtered) >= 1
    searched = repo.list_items(search='rolle')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
