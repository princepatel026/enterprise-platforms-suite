"""SQLite repository integration tests for Recipe Manager."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.recipes import RecipeItem
from app.infrastructure.repositories.recipes import SQLiteRecipeItemRepository


def _make_repo(tmp_path) -> SQLiteRecipeItemRepository:
    return SQLiteRecipeItemRepository(DatabaseManager(tmp_path / "recipes.db"))


def test_recipes_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RecipeItem(**{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Lemon Herb Pasta'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_recipes_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RecipeItem(**{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'}), RecipeItem(**{'name': 'Veggie Stir Fry', 'category': 'lunch', 'status': 'tested', 'times_cooked': 4, 'servings': 2, 'prep_minutes': 20, 'priority': 3, 'notes': 'High protein tofu'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='favorite')
    assert len(filtered) >= 1
    searched = repo.list_items(search='lemon')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
