"""SQLite repository integration tests for Audits."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.audits import SecAuditRun
from app.infrastructure.repositories.audits import SQLiteSecAuditRunRepository


def _make_repo(tmp_path) -> SQLiteSecAuditRunRepository:
    return SQLiteSecAuditRunRepository(DatabaseManager(tmp_path / "audits.db"))


def test_audits_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SecAuditRun(**{'name': 'Audits Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Audits.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Audits Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_audits_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SecAuditRun(**{'name': 'Audits Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Audits.'}), SecAuditRun(**{'name': 'Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Audits.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='audit')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
