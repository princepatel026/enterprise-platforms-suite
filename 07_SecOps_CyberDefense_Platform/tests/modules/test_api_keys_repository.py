"""SQLite repository integration tests for API Key Audits."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.api_keys import ApiKeyAudit
from app.infrastructure.repositories.api_keys import SQLiteApiKeyAuditRepository


def _make_repo(tmp_path) -> SQLiteApiKeyAuditRepository:
    return SQLiteApiKeyAuditRepository(DatabaseManager(tmp_path / "api_keys.db"))


def test_api_keys_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(ApiKeyAudit(**{'name': 'API Key Audits Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for API Key Audits.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'API Key Audits Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_api_keys_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([ApiKeyAudit(**{'name': 'API Key Audits Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for API Key Audits.'}), ApiKeyAudit(**{'name': 'API Key Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for API Key Audits.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='api k')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
