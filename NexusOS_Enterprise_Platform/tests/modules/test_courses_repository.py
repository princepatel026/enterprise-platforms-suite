"""SQLite repository integration tests for Course Progress Tracker."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.courses import CourseRecord
from app.infrastructure.repositories.courses import SQLiteCourseRecordRepository


def _make_repo(tmp_path) -> SQLiteCourseRecordRepository:
    return SQLiteCourseRecordRepository(DatabaseManager(tmp_path / "courses.db"))


def test_courses_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CourseRecord(**{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'System Design Fundamentals'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_courses_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CourseRecord(**{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'}), CourseRecord(**{'name': 'Advanced SQL Tuning', 'category': 'database', 'status': 'enrolled', 'lessons_done': 2, 'hours_spent': 2, 'lessons_total': 15, 'priority': 3, 'notes': 'Indexes and query plans'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='in_progress')
    assert len(filtered) >= 1
    searched = repo.list_items(search='syste')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
