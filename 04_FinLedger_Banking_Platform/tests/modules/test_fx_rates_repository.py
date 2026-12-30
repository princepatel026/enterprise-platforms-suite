"""SQLite repository integration tests for FX Rates."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.fx_rates import FxRateQuote
from app.infrastructure.repositories.fx_rates import SQLiteFxRateQuoteRepository


def _make_repo(tmp_path) -> SQLiteFxRateQuoteRepository:
    return SQLiteFxRateQuoteRepository(DatabaseManager(tmp_path / "fx_rates.db"))


def test_fx_rates_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(FxRateQuote(**{'name': 'FX Rates Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for FX Rates.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'FX Rates Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_fx_rates_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([FxRateQuote(**{'name': 'FX Rates Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for FX Rates.'}), FxRateQuote(**{'name': 'FX Rates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for FX Rates.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='fx ra')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
