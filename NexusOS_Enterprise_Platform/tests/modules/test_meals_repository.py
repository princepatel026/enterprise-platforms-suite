"""SQLite repository integration tests for Meal & Nutrition Log."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.meals import MealLog
from app.infrastructure.repositories.meals import SQLiteMealLogRepository


def _make_repo(tmp_path) -> SQLiteMealLogRepository:
    return SQLiteMealLogRepository(DatabaseManager(tmp_path / "meals.db"))


def test_meals_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(MealLog(**{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Grilled Chicken Bowl'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_meals_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([MealLog(**{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'}), MealLog(**{'name': 'Greek Yogurt Parfait', 'category': 'breakfast', 'status': 'logged', 'calories': 320, 'protein_grams': 24, 'target_calories': 400, 'priority': 3, 'notes': 'Berries and oats'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='balanced')
    assert len(filtered) >= 1
    searched = repo.list_items(search='grill')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
