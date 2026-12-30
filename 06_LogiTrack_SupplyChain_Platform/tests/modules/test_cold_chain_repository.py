"""SQLite repository integration tests for Cold Chain."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.cold_chain import TempReading
from app.infrastructure.repositories.cold_chain import SQLiteTempReadingRepository


def _make_repo(tmp_path) -> SQLiteTempReadingRepository:
    return SQLiteTempReadingRepository(DatabaseManager(tmp_path / "cold_chain.db"))


def test_cold_chain_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TempReading(**{'name': 'Cold Chain Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Cold Chain.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Cold Chain Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_cold_chain_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TempReading(**{'name': 'Cold Chain Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Cold Chain.'}), TempReading(**{'name': 'Cold Chain Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Cold Chain.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='cold ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
