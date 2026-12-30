"""SQLite repository integration tests for IDS Signatures."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.ids_events import IdsSignature
from app.infrastructure.repositories.ids_events import SQLiteIdsSignatureRepository


def _make_repo(tmp_path) -> SQLiteIdsSignatureRepository:
    return SQLiteIdsSignatureRepository(DatabaseManager(tmp_path / "ids_events.db"))


def test_ids_events_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(IdsSignature(**{'name': 'IDS Signatures Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for IDS Signatures.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'IDS Signatures Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_ids_events_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([IdsSignature(**{'name': 'IDS Signatures Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for IDS Signatures.'}), IdsSignature(**{'name': 'IDS Signatures Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for IDS Signatures.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='ids s')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
