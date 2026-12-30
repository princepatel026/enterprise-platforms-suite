"""SQLite repository integration tests for Secrets Vault."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.secrets_meta import SecretMetadata
from app.infrastructure.repositories.secrets_meta import SQLiteSecretMetadataRepository


def _make_repo(tmp_path) -> SQLiteSecretMetadataRepository:
    return SQLiteSecretMetadataRepository(DatabaseManager(tmp_path / "secrets_meta.db"))


def test_secrets_meta_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(SecretMetadata(**{'name': 'Secrets Vault Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Secrets Vault.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Secrets Vault Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_secrets_meta_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([SecretMetadata(**{'name': 'Secrets Vault Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Secrets Vault.'}), SecretMetadata(**{'name': 'Secrets Vault Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Secrets Vault.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='secre')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
