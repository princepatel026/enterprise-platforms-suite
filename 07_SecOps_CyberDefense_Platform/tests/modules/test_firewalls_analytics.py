"""Analytics and exporter tests for Firewall Rules."""
from __future__ import annotations

from app.analytics.metrics.firewalls import FirewallRuleAnalytics
from app.domain.models.firewalls import FirewallRule
from app.infrastructure.exporters.firewalls import export_csv, export_json, export_markdown


def test_firewalls_analytics_summary_and_buckets() -> None:
    items = [
        FirewallRule(id=1, **{'name': 'Firewall Rules Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Firewall Rules.'}),
        FirewallRule(id=2, **{'name': 'Firewall Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Firewall Rules.'}),
    ]
    summary = FirewallRuleAnalytics.summarize(items)
    assert summary["module"] == "firewalls"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = FirewallRuleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FirewallRuleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FirewallRuleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_firewalls_exporters() -> None:
    items = [FirewallRule(id=1, **{'name': 'Firewall Rules Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Firewall Rules.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Firewall Rules Record Alpha' in json_text
    assert "# Firewall Rules Export" in md_text
