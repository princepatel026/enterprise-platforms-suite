"""Analytics and exporter tests for Fuel Logs."""
from __future__ import annotations

from app.analytics.metrics.fuel_logs import FuelEntryAnalytics
from app.domain.models.fuel_logs import FuelEntry
from app.infrastructure.exporters.fuel_logs import export_csv, export_json, export_markdown


def test_fuel_logs_analytics_summary_and_buckets() -> None:
    items = [
        FuelEntry(id=1, **{'name': 'Fuel Logs Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Fuel Logs.'}),
        FuelEntry(id=2, **{'name': 'Fuel Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Fuel Logs.'}),
    ]
    summary = FuelEntryAnalytics.summarize(items)
    assert summary["module"] == "fuel_logs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = FuelEntryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FuelEntryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FuelEntryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_fuel_logs_exporters() -> None:
    items = [FuelEntry(id=1, **{'name': 'Fuel Logs Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Fuel Logs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Fuel Logs Record Alpha' in json_text
    assert "# Fuel Logs Export" in md_text
