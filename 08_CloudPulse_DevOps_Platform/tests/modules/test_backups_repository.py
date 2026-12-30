"""SQLite repository integration tests for Backups."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.backups import BackupJob
from app.infrastructure.repositories.backups import SQLiteBackupJobRepository


def _make_repo(tmp_path) -> SQLiteBackupJobRepository:
    return SQLiteBackupJobRepository(DatabaseManager(tmp_path / "backups.db"))


def test_backups_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(BackupJob(**{'name': 'Backups Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Backups.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Backups Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_backups_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([BackupJob(**{'name': 'Backups Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Backups.'}), BackupJob(**{'name': 'Backups Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Backups.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='backu')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
