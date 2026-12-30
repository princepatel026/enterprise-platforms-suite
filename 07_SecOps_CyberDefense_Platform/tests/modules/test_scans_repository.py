"""SQLite repository integration tests for Authorized Scans."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.scans import AuthorizedScan
from app.infrastructure.repositories.scans import SQLiteAuthorizedScanRepository


def _make_repo(tmp_path) -> SQLiteAuthorizedScanRepository:
    return SQLiteAuthorizedScanRepository(DatabaseManager(tmp_path / "scans.db"))


def test_scans_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(AuthorizedScan(**{'name': 'Authorized Scans Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Authorized Scans.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Authorized Scans Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_scans_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([AuthorizedScan(**{'name': 'Authorized Scans Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Authorized Scans.'}), AuthorizedScan(**{'name': 'Authorized Scans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Authorized Scans.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='autho')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
