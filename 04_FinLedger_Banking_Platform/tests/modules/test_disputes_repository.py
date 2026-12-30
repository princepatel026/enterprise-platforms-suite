"""SQLite repository integration tests for Disputes."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.disputes import ClientDispute
from app.infrastructure.repositories.disputes import SQLiteClientDisputeRepository


def _make_repo(tmp_path) -> SQLiteClientDisputeRepository:
    return SQLiteClientDisputeRepository(DatabaseManager(tmp_path / "disputes.db"))


def test_disputes_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ClientDispute(**{'name': 'Disputes Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Disputes.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Disputes Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_disputes_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ClientDispute(**{'name': 'Disputes Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Disputes.'}), ClientDispute(**{'name': 'Disputes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Disputes.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='dispu')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
