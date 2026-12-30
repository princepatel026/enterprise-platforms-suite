"""Analytics and exporter tests for Edge Gateways."""
from __future__ import annotations

from app.analytics.metrics.gateways import EdgeGatewayAnalytics
from app.domain.models.gateways import EdgeGateway
from app.infrastructure.exporters.gateways import export_csv, export_json, export_markdown


def test_gateways_analytics_summary_and_buckets() -> None:
    items = [
        EdgeGateway(id=1, **{'name': 'Edge Gateways Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Edge Gateways.'}),
        EdgeGateway(id=2, **{'name': 'Edge Gateways Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Edge Gateways.'}),
    ]
    summary = EdgeGatewayAnalytics.summarize(items)
    assert summary["module"] == "gateways"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = EdgeGatewayAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EdgeGatewayAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EdgeGatewayAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_gateways_exporters() -> None:
    items = [EdgeGateway(id=1, **{'name': 'Edge Gateways Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Edge Gateways.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Edge Gateways Record Alpha' in json_text
    assert "# Edge Gateways Export" in md_text
