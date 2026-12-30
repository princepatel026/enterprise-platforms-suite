"""SQLite repository integration tests for Library Books."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.library_books import LibraryBook
from app.infrastructure.repositories.library_books import SQLiteLibraryBookRepository


def _make_repo(tmp_path) -> SQLiteLibraryBookRepository:
    return SQLiteLibraryBookRepository(DatabaseManager(tmp_path / "library_books.db"))


def test_library_books_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(LibraryBook(**{'name': 'Library Books Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Library Books.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Library Books Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_library_books_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([LibraryBook(**{'name': 'Library Books Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Library Books.'}), LibraryBook(**{'name': 'Library Books Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Library Books.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='libra')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
