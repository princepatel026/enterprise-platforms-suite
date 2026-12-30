"""SQLite repository integration tests for Courses."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.courses import CourseCatalog
from app.infrastructure.repositories.courses import SQLiteCourseCatalogRepository


def _make_repo(tmp_path) -> SQLiteCourseCatalogRepository:
    return SQLiteCourseCatalogRepository(DatabaseManager(tmp_path / "courses.db"))


def test_courses_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CourseCatalog(**{'name': 'Courses Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Courses.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Courses Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_courses_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CourseCatalog(**{'name': 'Courses Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Courses.'}), CourseCatalog(**{'name': 'Courses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Courses.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='cours')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
