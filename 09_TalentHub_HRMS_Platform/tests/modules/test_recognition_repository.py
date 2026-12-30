"""SQLite repository integration tests for Recognition."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.recognition import KudosRecord
from app.infrastructure.repositories.recognition import SQLiteKudosRecordRepository


def _make_repo(tmp_path) -> SQLiteKudosRecordRepository:
    return SQLiteKudosRecordRepository(DatabaseManager(tmp_path / "recognition.db"))


def test_recognition_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(KudosRecord(**{'name': 'Recognition Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Recognition.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Recognition Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_recognition_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([KudosRecord(**{'name': 'Recognition Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Recognition.'}), KudosRecord(**{'name': 'Recognition Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Recognition.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='recog')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
