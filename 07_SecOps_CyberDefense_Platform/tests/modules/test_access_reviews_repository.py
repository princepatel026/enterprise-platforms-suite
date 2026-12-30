"""SQLite repository integration tests for Access Reviews."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.access_reviews import AccessReview
from app.infrastructure.repositories.access_reviews import SQLiteAccessReviewRepository


def _make_repo(tmp_path) -> SQLiteAccessReviewRepository:
    return SQLiteAccessReviewRepository(DatabaseManager(tmp_path / "access_reviews.db"))


def test_access_reviews_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(AccessReview(**{'name': 'Access Reviews Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Access Reviews.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Access Reviews Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_access_reviews_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([AccessReview(**{'name': 'Access Reviews Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Access Reviews.'}), AccessReview(**{'name': 'Access Reviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Access Reviews.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='acces')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
