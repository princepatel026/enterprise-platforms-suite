"""SQLite repository integration tests for Firewall Rules."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.firewalls import FirewallRule
from app.infrastructure.repositories.firewalls import SQLiteFirewallRuleRepository


def _make_repo(tmp_path) -> SQLiteFirewallRuleRepository:
    return SQLiteFirewallRuleRepository(DatabaseManager(tmp_path / "firewalls.db"))


def test_firewalls_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(FirewallRule(**{'name': 'Firewall Rules Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Firewall Rules.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Firewall Rules Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_firewalls_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([FirewallRule(**{'name': 'Firewall Rules Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Firewall Rules.'}), FirewallRule(**{'name': 'Firewall Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Firewall Rules.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='firew')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
