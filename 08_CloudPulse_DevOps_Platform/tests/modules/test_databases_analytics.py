"""Analytics and exporter tests for Databases."""
from __future__ import annotations

from app.analytics.metrics.databases import ManagedDbAnalytics
from app.domain.models.databases import ManagedDb
from app.infrastructure.exporters.databases import export_csv, export_json, export_markdown


def test_databases_analytics_summary_and_buckets() -> None:
    items = [
        ManagedDb(id=1, **{'name': 'Databases Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Databases.'}),
        ManagedDb(id=2, **{'name': 'Databases Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Databases.'}),
    ]
    summary = ManagedDbAnalytics.summarize(items)
    assert summary["module"] == "databases"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = ManagedDbAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ManagedDbAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ManagedDbAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_databases_exporters() -> None:
    items = [ManagedDb(id=1, **{'name': 'Databases Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Databases.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Databases Record Alpha' in json_text
    assert "# Databases Export" in md_text
