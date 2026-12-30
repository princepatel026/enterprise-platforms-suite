"""SQLite repository integration tests for Knowledge Base."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.knowledge import Article
from app.infrastructure.repositories.knowledge import SQLiteArticleRepository


def _make_repo(tmp_path) -> SQLiteArticleRepository:
    return SQLiteArticleRepository(DatabaseManager(tmp_path / "knowledge.db"))


def test_knowledge_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Article(**{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Onboarding Runbook'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_knowledge_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Article(**{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'}), Article(**{'name': 'Release Checklist', 'category': 'engineering', 'status': 'reviewed', 'view_count': 64, 'helpful_votes': 11, 'target_views': 80, 'priority': 2, 'notes': 'Verify CI green'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='published')
    assert len(filtered) >= 1
    searched = repo.list_items(search='onboa')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
