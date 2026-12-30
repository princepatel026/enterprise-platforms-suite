"""SQLite repository integration tests for Categories."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.categories import CatalogCategory
from app.infrastructure.repositories.categories import SQLiteCatalogCategoryRepository


def _make_repo(tmp_path) -> SQLiteCatalogCategoryRepository:
    return SQLiteCatalogCategoryRepository(DatabaseManager(tmp_path / "categories.db"))


def test_categories_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CatalogCategory(**{'name': 'Categories Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Categories.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Categories Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_categories_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CatalogCategory(**{'name': 'Categories Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Categories.'}), CatalogCategory(**{'name': 'Categories Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Categories.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='categ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
