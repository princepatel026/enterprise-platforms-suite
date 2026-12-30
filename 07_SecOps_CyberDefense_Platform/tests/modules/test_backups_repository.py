"""SQLite repository integration tests for DR Tests."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.backups import RecoveryTest
from app.infrastructure.repositories.backups import SQLiteRecoveryTestRepository


def _make_repo(tmp_path) -> SQLiteRecoveryTestRepository:
    return SQLiteRecoveryTestRepository(DatabaseManager(tmp_path / "backups.db"))


def test_backups_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(RecoveryTest(**{'name': 'DR Tests Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for DR Tests.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'DR Tests Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_backups_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([RecoveryTest(**{'name': 'DR Tests Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for DR Tests.'}), RecoveryTest(**{'name': 'DR Tests Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for DR Tests.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='dr te')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
