"""Analytics and exporter tests for Pricing Rules."""
from __future__ import annotations

from app.analytics.metrics.pricing_rules import PricingRuleAnalytics
from app.domain.models.pricing_rules import PricingRule
from app.infrastructure.exporters.pricing_rules import export_csv, export_json, export_markdown


def test_pricing_rules_analytics_summary_and_buckets() -> None:
    items = [
        PricingRule(id=1, **{'name': 'Pricing Rules Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Pricing Rules.'}),
        PricingRule(id=2, **{'name': 'Pricing Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Pricing Rules.'}),
    ]
    summary = PricingRuleAnalytics.summarize(items)
    assert summary["module"] == "pricing_rules"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = PricingRuleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PricingRuleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PricingRuleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_pricing_rules_exporters() -> None:
    items = [PricingRule(id=1, **{'name': 'Pricing Rules Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Pricing Rules.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Pricing Rules Record Alpha' in json_text
    assert "# Pricing Rules Export" in md_text
