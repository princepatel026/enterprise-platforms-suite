"""SQLite repository integration tests for Freight Billing."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.invoices import FreightInvoice
from app.infrastructure.repositories.invoices import SQLiteFreightInvoiceRepository


def _make_repo(tmp_path) -> SQLiteFreightInvoiceRepository:
    return SQLiteFreightInvoiceRepository(DatabaseManager(tmp_path / "invoices.db"))


def test_invoices_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(FreightInvoice(**{'name': 'Freight Billing Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Freight Billing.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Freight Billing Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_invoices_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([FreightInvoice(**{'name': 'Freight Billing Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Freight Billing.'}), FreightInvoice(**{'name': 'Freight Billing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Freight Billing.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='freig')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
