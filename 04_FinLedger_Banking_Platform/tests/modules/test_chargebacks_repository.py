"""SQLite repository integration tests for Chargebacks."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.chargebacks import ChargebackCase
from app.infrastructure.repositories.chargebacks import SQLiteChargebackCaseRepository


def _make_repo(tmp_path) -> SQLiteChargebackCaseRepository:
    return SQLiteChargebackCaseRepository(DatabaseManager(tmp_path / "chargebacks.db"))


def test_chargebacks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ChargebackCase(**{'name': 'Chargebacks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Chargebacks.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Chargebacks Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_chargebacks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ChargebackCase(**{'name': 'Chargebacks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Chargebacks.'}), ChargebackCase(**{'name': 'Chargebacks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Chargebacks.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='charg')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
