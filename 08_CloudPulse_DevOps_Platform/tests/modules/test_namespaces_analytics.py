"""Analytics and exporter tests for Namespaces."""
from __future__ import annotations

from app.analytics.metrics.namespaces import NamespaceUnitAnalytics
from app.domain.models.namespaces import NamespaceUnit
from app.infrastructure.exporters.namespaces import export_csv, export_json, export_markdown


def test_namespaces_analytics_summary_and_buckets() -> None:
    items = [
        NamespaceUnit(id=1, **{'name': 'Namespaces Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Namespaces.'}),
        NamespaceUnit(id=2, **{'name': 'Namespaces Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Namespaces.'}),
    ]
    summary = NamespaceUnitAnalytics.summarize(items)
    assert summary["module"] == "namespaces"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = NamespaceUnitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = NamespaceUnitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = NamespaceUnitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_namespaces_exporters() -> None:
    items = [NamespaceUnit(id=1, **{'name': 'Namespaces Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Namespaces.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Namespaces Record Alpha' in json_text
    assert "# Namespaces Export" in md_text
