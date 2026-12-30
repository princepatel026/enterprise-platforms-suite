"""Analytics and exporter tests for HR Policies."""
from __future__ import annotations

from app.analytics.metrics.policies import HrPolicyAnalytics
from app.domain.models.policies import HrPolicy
from app.infrastructure.exporters.policies import export_csv, export_json, export_markdown


def test_policies_analytics_summary_and_buckets() -> None:
    items = [
        HrPolicy(id=1, **{'name': 'HR Policies Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for HR Policies.'}),
        HrPolicy(id=2, **{'name': 'HR Policies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for HR Policies.'}),
    ]
    summary = HrPolicyAnalytics.summarize(items)
    assert summary["module"] == "policies"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 116
    assert isinstance(summary["status_breakdown"], dict)
    top = HrPolicyAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HrPolicyAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HrPolicyAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_policies_exporters() -> None:
    items = [HrPolicy(id=1, **{'name': 'HR Policies Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for HR Policies.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'HR Policies Record Alpha' in json_text
    assert "# HR Policies Export" in md_text
