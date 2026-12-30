"""SQLite repository integration tests for Knowledge Notes."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.notes import Note
from app.infrastructure.repositories.notes import SQLiteNoteRepository


def _make_repo(tmp_path) -> SQLiteNoteRepository:
    return SQLiteNoteRepository(DatabaseManager(tmp_path / "notes.db"))


def test_notes_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Note(**{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Architecture Checklist'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_notes_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Note(**{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'}), Note(**{'name': 'Meeting Takeaways', 'category': 'team', 'status': 'active', 'word_count': 110, 'revision_count': 1, 'target_words': 100, 'priority': 3, 'notes': 'Weekly sync'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='pinned')
    assert len(filtered) >= 1
    searched = repo.list_items(search='archi')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
