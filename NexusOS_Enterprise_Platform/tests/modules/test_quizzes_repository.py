"""SQLite repository integration tests for Quiz Bank."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.quizzes import QuizRecord
from app.infrastructure.repositories.quizzes import SQLiteQuizRecordRepository


def _make_repo(tmp_path) -> SQLiteQuizRecordRepository:
    return SQLiteQuizRecordRepository(DatabaseManager(tmp_path / "quizzes.db"))


def test_quizzes_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(QuizRecord(**{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'REST API Design Quiz'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_quizzes_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([QuizRecord(**{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'}), QuizRecord(**{'name': 'Security Basics Quiz', 'category': 'security', 'status': 'attempted', 'score_pct': 68, 'attempts': 1, 'pass_pct': 75, 'priority': 1, 'notes': 'Review OWASP Top 10'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='passed')
    assert len(filtered) >= 1
    searched = repo.list_items(search='rest ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
