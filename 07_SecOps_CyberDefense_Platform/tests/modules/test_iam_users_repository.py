"""SQLite repository integration tests for IAM Identities."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.iam_users import IdentityRecord
from app.infrastructure.repositories.iam_users import SQLiteIdentityRecordRepository


def _make_repo(tmp_path) -> SQLiteIdentityRecordRepository:
    return SQLiteIdentityRecordRepository(DatabaseManager(tmp_path / "iam_users.db"))


def test_iam_users_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(IdentityRecord(**{'name': 'IAM Identities Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for IAM Identities.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'IAM Identities Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_iam_users_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([IdentityRecord(**{'name': 'IAM Identities Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for IAM Identities.'}), IdentityRecord(**{'name': 'IAM Identities Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for IAM Identities.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='iam i')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
