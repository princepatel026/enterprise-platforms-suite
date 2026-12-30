"""Analytics and exporter tests for Drivers."""
from __future__ import annotations

from app.analytics.metrics.drivers import DriverProfileAnalytics
from app.domain.models.drivers import DriverProfile
from app.infrastructure.exporters.drivers import export_csv, export_json, export_markdown


def test_drivers_analytics_summary_and_buckets() -> None:
    items = [
        DriverProfile(id=1, **{'name': 'Drivers Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Drivers.'}),
        DriverProfile(id=2, **{'name': 'Drivers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Drivers.'}),
    ]
    summary = DriverProfileAnalytics.summarize(items)
    assert summary["module"] == "drivers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = DriverProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DriverProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DriverProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_drivers_exporters() -> None:
    items = [DriverProfile(id=1, **{'name': 'Drivers Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Drivers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Drivers Record Alpha' in json_text
    assert "# Drivers Export" in md_text
