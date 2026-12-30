"""SQLite repository integration tests for Bookmark Vault."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.bookmarks import Bookmark
from app.infrastructure.repositories.bookmarks import SQLiteBookmarkRepository


def _make_repo(tmp_path) -> SQLiteBookmarkRepository:
    return SQLiteBookmarkRepository(DatabaseManager(tmp_path / "bookmarks.db"))


def test_bookmarks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Bookmark(**{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'FastAPI Documentation'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_bookmarks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Bookmark(**{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'}), Bookmark(**{'name': 'SQLite WAL Guide', 'category': 'database', 'status': 'verified', 'click_count': 12, 'quality_rating': 4, 'review_days': 60, 'priority': 3, 'notes': 'https://sqlite.org/wal.html'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='favorite')
    assert len(filtered) >= 1
    searched = repo.list_items(search='fasta')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
