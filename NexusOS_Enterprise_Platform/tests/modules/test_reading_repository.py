"""SQLite repository integration tests for Reading Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.reading import BookRecord
from app.infrastructure.repositories.reading import SQLiteBookRecordRepository


def _make_repo(tmp_path) -> SQLiteBookRecordRepository:
    return SQLiteBookRecordRepository(DatabaseManager(tmp_path / "reading.db"))


def test_reading_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(BookRecord(**{'name': 'Designing Data-Intensive Apps', 'category': 'tech', 'status': 'reading', 'pages_read': 210, 'rating': 5, 'total_pages': 616, 'priority': 1, 'notes': 'Martin Kleppmann'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Designing Data-Intensive Apps'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_reading_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([BookRecord(**{'name': 'Designing Data-Intensive Apps', 'category': 'tech', 'status': 'reading', 'pages_read': 210, 'rating': 5, 'total_pages': 616, 'priority': 1, 'notes': 'Martin Kleppmann'}), BookRecord(**{'name': 'Deep Work', 'category': 'productivity', 'status': 'finished', 'pages_read': 296, 'rating': 5, 'total_pages': 296, 'priority': 2, 'notes': 'Cal Newport'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='reading')
    assert len(filtered) >= 1
    searched = repo.list_items(search='desig')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
