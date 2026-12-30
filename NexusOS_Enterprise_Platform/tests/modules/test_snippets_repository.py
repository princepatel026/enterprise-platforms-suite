"""SQLite repository integration tests for Code Snippet Vault."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.snippets import CodeSnippet
from app.infrastructure.repositories.snippets import SQLiteCodeSnippetRepository


def _make_repo(tmp_path) -> SQLiteCodeSnippetRepository:
    return SQLiteCodeSnippetRepository(DatabaseManager(tmp_path / "snippets.db"))


def test_snippets_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(CodeSnippet(**{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'SQLite WAL Connection'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_snippets_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([CodeSnippet(**{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'}), CodeSnippet(**{'name': 'Pytest Fixture Factory', 'category': 'testing', 'status': 'verified', 'use_count': 18, 'stars': 4, 'line_count': 18, 'priority': 2, 'notes': 'Reusable tmp_path DB'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='favorite')
    assert len(filtered) >= 1
    searched = repo.list_items(search='sqlit')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
