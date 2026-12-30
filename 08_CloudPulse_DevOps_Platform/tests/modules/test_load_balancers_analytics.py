"""Analytics and exporter tests for Load Balancers."""
from __future__ import annotations

from app.analytics.metrics.load_balancers import LoadBalancerAnalytics
from app.domain.models.load_balancers import LoadBalancer
from app.infrastructure.exporters.load_balancers import export_csv, export_json, export_markdown


def test_load_balancers_analytics_summary_and_buckets() -> None:
    items = [
        LoadBalancer(id=1, **{'name': 'Load Balancers Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Load Balancers.'}),
        LoadBalancer(id=2, **{'name': 'Load Balancers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Load Balancers.'}),
    ]
    summary = LoadBalancerAnalytics.summarize(items)
    assert summary["module"] == "load_balancers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = LoadBalancerAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LoadBalancerAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LoadBalancerAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_load_balancers_exporters() -> None:
    items = [LoadBalancer(id=1, **{'name': 'Load Balancers Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Load Balancers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Load Balancers Record Alpha' in json_text
    assert "# Load Balancers Export" in md_text
