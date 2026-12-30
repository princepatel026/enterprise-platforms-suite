"""Analytics and exporter tests for Ingress Routes."""
from __future__ import annotations

from app.analytics.metrics.ingress import IngressRouteAnalytics
from app.domain.models.ingress import IngressRoute
from app.infrastructure.exporters.ingress import export_csv, export_json, export_markdown


def test_ingress_analytics_summary_and_buckets() -> None:
    items = [
        IngressRoute(id=1, **{'name': 'Ingress Routes Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Ingress Routes.'}),
        IngressRoute(id=2, **{'name': 'Ingress Routes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Ingress Routes.'}),
    ]
    summary = IngressRouteAnalytics.summarize(items)
    assert summary["module"] == "ingress"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = IngressRouteAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IngressRouteAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IngressRouteAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_ingress_exporters() -> None:
    items = [IngressRoute(id=1, **{'name': 'Ingress Routes Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Ingress Routes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Ingress Routes Record Alpha' in json_text
    assert "# Ingress Routes Export" in md_text
