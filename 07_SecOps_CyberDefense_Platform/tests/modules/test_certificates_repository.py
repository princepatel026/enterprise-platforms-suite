"""SQLite repository integration tests for TLS Certificates."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.certificates import TlsCertRecord
from app.infrastructure.repositories.certificates import SQLiteTlsCertRecordRepository


def _make_repo(tmp_path) -> SQLiteTlsCertRecordRepository:
    return SQLiteTlsCertRecordRepository(DatabaseManager(tmp_path / "certificates.db"))


def test_certificates_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(TlsCertRecord(**{'name': 'TLS Certificates Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for TLS Certificates.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'TLS Certificates Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_certificates_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([TlsCertRecord(**{'name': 'TLS Certificates Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for TLS Certificates.'}), TlsCertRecord(**{'name': 'TLS Certificates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for TLS Certificates.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='tls c')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
