"""SQLite repository integration tests for Tax Filings."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.tax_filings import TaxFiling
from app.infrastructure.repositories.tax_filings import SQLiteTaxFilingRepository


def _make_repo(tmp_path) -> SQLiteTaxFilingRepository:
    return SQLiteTaxFilingRepository(DatabaseManager(tmp_path / "tax_filings.db"))


def test_tax_filings_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TaxFiling(**{'name': 'Tax Filings Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Tax Filings.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Tax Filings Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_tax_filings_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TaxFiling(**{'name': 'Tax Filings Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Tax Filings.'}), TaxFiling(**{'name': 'Tax Filings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Tax Filings.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='tax f')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
