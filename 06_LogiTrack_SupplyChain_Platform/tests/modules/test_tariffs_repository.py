"""SQLite repository integration tests for Tariff Codes."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.tariffs import TariffCode
from app.infrastructure.repositories.tariffs import SQLiteTariffCodeRepository


def _make_repo(tmp_path) -> SQLiteTariffCodeRepository:
    return SQLiteTariffCodeRepository(DatabaseManager(tmp_path / "tariffs.db"))


def test_tariffs_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TariffCode(**{'name': 'Tariff Codes Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Tariff Codes.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Tariff Codes Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_tariffs_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TariffCode(**{'name': 'Tariff Codes Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Tariff Codes.'}), TariffCode(**{'name': 'Tariff Codes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Tariff Codes.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='tarif')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
