"""Analytics and exporter tests for Endpoints."""
from __future__ import annotations

from app.analytics.metrics.endpoints import EndpointAgentAnalytics
from app.domain.models.endpoints import EndpointAgent
from app.infrastructure.exporters.endpoints import export_csv, export_json, export_markdown


def test_endpoints_analytics_summary_and_buckets() -> None:
    items = [
        EndpointAgent(id=1, **{'name': 'Endpoints Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Endpoints.'}),
        EndpointAgent(id=2, **{'name': 'Endpoints Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Endpoints.'}),
    ]
    summary = EndpointAgentAnalytics.summarize(items)
    assert summary["module"] == "endpoints"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = EndpointAgentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EndpointAgentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EndpointAgentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_endpoints_exporters() -> None:
    items = [EndpointAgent(id=1, **{'name': 'Endpoints Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Endpoints.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Endpoints Record Alpha' in json_text
    assert "# Endpoints Export" in md_text
