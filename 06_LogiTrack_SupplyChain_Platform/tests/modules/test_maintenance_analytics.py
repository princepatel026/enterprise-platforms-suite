"""Analytics and exporter tests for Maintenance."""
from __future__ import annotations

from app.analytics.metrics.maintenance import ServiceWorkAnalytics
from app.domain.models.maintenance import ServiceWork
from app.infrastructure.exporters.maintenance import export_csv, export_json, export_markdown


def test_maintenance_analytics_summary_and_buckets() -> None:
    items = [
        ServiceWork(id=1, **{'name': 'Maintenance Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Maintenance.'}),
        ServiceWork(id=2, **{'name': 'Maintenance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Maintenance.'}),
    ]
    summary = ServiceWorkAnalytics.summarize(items)
    assert summary["module"] == "maintenance"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = ServiceWorkAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ServiceWorkAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ServiceWorkAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_maintenance_exporters() -> None:
    items = [ServiceWork(id=1, **{'name': 'Maintenance Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Maintenance.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Maintenance Record Alpha' in json_text
    assert "# Maintenance Export" in md_text
