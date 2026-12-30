"""Analytics and exporter tests for Policies."""
from __future__ import annotations

from app.analytics.metrics.policies import SecurityPolicyAnalytics
from app.domain.models.policies import SecurityPolicy
from app.infrastructure.exporters.policies import export_csv, export_json, export_markdown


def test_policies_analytics_summary_and_buckets() -> None:
    items = [
        SecurityPolicy(id=1, **{'name': 'Policies Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Policies.'}),
        SecurityPolicy(id=2, **{'name': 'Policies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Policies.'}),
    ]
    summary = SecurityPolicyAnalytics.summarize(items)
    assert summary["module"] == "policies"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = SecurityPolicyAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SecurityPolicyAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SecurityPolicyAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_policies_exporters() -> None:
    items = [SecurityPolicy(id=1, **{'name': 'Policies Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Policies.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Policies Record Alpha' in json_text
    assert "# Policies Export" in md_text
