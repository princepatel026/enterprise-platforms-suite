"""SQLite repository integration tests for Invoice Management."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.invoices import Invoice
from app.infrastructure.repositories.invoices import SQLiteInvoiceRepository


def _make_repo(tmp_path) -> SQLiteInvoiceRepository:
    return SQLiteInvoiceRepository(DatabaseManager(tmp_path / "invoices.db"))


def test_invoices_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(Invoice(**{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'INV-2026-001 Acme Corp'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_invoices_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([Invoice(**{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'}), Invoice(**{'name': 'INV-2026-002 Beta Ltd', 'category': 'retainer', 'status': 'paid', 'amount_cents': 85000, 'line_items': 2, 'due_days': 15, 'priority': 2, 'notes': 'Q4 support'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='sent')
    assert len(filtered) >= 1
    searched = repo.list_items(search='inv-2')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
