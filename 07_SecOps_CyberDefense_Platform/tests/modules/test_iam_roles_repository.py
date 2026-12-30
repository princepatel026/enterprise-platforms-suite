"""SQLite repository integration tests for IAM Roles."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.iam_roles import AccessRole
from app.infrastructure.repositories.iam_roles import SQLiteAccessRoleRepository


def _make_repo(tmp_path) -> SQLiteAccessRoleRepository:
    return SQLiteAccessRoleRepository(DatabaseManager(tmp_path / "iam_roles.db"))


def test_iam_roles_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(AccessRole(**{'name': 'IAM Roles Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for IAM Roles.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'IAM Roles Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_iam_roles_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([AccessRole(**{'name': 'IAM Roles Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for IAM Roles.'}), AccessRole(**{'name': 'IAM Roles Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for IAM Roles.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='iam r')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
