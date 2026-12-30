"""SQLite repository integration tests for Pricing Rules."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.pricing_rules import PricingRule
from app.infrastructure.repositories.pricing_rules import SQLitePricingRuleRepository


def _make_repo(tmp_path) -> SQLitePricingRuleRepository:
    return SQLitePricingRuleRepository(DatabaseManager(tmp_path / "pricing_rules.db"))


def test_pricing_rules_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PricingRule(**{'name': 'Pricing Rules Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Pricing Rules.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Pricing Rules Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_pricing_rules_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PricingRule(**{'name': 'Pricing Rules Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Pricing Rules.'}), PricingRule(**{'name': 'Pricing Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Pricing Rules.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='prici')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
