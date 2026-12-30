"""SQLite repository integration tests for EV Chargers."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.ev_chargers import EvCharger
from app.infrastructure.repositories.ev_chargers import SQLiteEvChargerRepository


def _make_repo(tmp_path) -> SQLiteEvChargerRepository:
    return SQLiteEvChargerRepository(DatabaseManager(tmp_path / "ev_chargers.db"))


def test_ev_chargers_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(EvCharger(**{'name': 'EV Chargers Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for EV Chargers.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'EV Chargers Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_ev_chargers_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([EvCharger(**{'name': 'EV Chargers Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for EV Chargers.'}), EvCharger(**{'name': 'EV Chargers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for EV Chargers.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='ev ch')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
