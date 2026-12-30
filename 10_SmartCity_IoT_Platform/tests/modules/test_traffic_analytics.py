"""Analytics and exporter tests for Traffic Flow."""
from __future__ import annotations

from app.analytics.metrics.traffic import TrafficFlowAnalytics
from app.domain.models.traffic import TrafficFlow
from app.infrastructure.exporters.traffic import export_csv, export_json, export_markdown


def test_traffic_analytics_summary_and_buckets() -> None:
    items = [
        TrafficFlow(id=1, **{'name': 'Traffic Flow Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Traffic Flow.'}),
        TrafficFlow(id=2, **{'name': 'Traffic Flow Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Traffic Flow.'}),
    ]
    summary = TrafficFlowAnalytics.summarize(items)
    assert summary["module"] == "traffic"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = TrafficFlowAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TrafficFlowAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TrafficFlowAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_traffic_exporters() -> None:
    items = [TrafficFlow(id=1, **{'name': 'Traffic Flow Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Traffic Flow.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Traffic Flow Record Alpha' in json_text
    assert "# Traffic Flow Export" in md_text
