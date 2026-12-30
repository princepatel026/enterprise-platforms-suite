"""SQLite repository integration tests for Book Loans."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.book_loans import BookLoan
from app.infrastructure.repositories.book_loans import SQLiteBookLoanRepository


def _make_repo(tmp_path) -> SQLiteBookLoanRepository:
    return SQLiteBookLoanRepository(DatabaseManager(tmp_path / "book_loans.db"))


def test_book_loans_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(BookLoan(**{'name': 'Book Loans Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Book Loans.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Book Loans Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_book_loans_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([BookLoan(**{'name': 'Book Loans Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Book Loans.'}), BookLoan(**{'name': 'Book Loans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Book Loans.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='book ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
