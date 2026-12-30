"""SQLite repository integration tests for DNS Auditing."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.dns_records import DnsAuditItem
from app.infrastructure.repositories.dns_records import SQLiteDnsAuditItemRepository


def _make_repo(tmp_path) -> SQLiteDnsAuditItemRepository:
    return SQLiteDnsAuditItemRepository(DatabaseManager(tmp_path / "dns_records.db"))


def test_dns_records_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(DnsAuditItem(**{'name': 'DNS Auditing Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for DNS Auditing.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'DNS Auditing Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_dns_records_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([DnsAuditItem(**{'name': 'DNS Auditing Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for DNS Auditing.'}), DnsAuditItem(**{'name': 'DNS Auditing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for DNS Auditing.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='dns a')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
