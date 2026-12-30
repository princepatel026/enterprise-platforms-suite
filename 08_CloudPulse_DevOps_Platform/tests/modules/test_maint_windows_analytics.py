"""Analytics and exporter tests for Maintenance."""
from __future__ import annotations

from app.analytics.metrics.maint_windows import MaintWindowAnalytics
from app.domain.models.maint_windows import MaintWindow
from app.infrastructure.exporters.maint_windows import export_csv, export_json, export_markdown


def test_maint_windows_analytics_summary_and_buckets() -> None:
    items = [
        MaintWindow(id=1, **{'name': 'Maintenance Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Maintenance.'}),
        MaintWindow(id=2, **{'name': 'Maintenance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Maintenance.'}),
    ]
    summary = MaintWindowAnalytics.summarize(items)
    assert summary["module"] == "maint_windows"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 125
    assert isinstance(summary["status_breakdown"], dict)
    top = MaintWindowAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MaintWindowAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MaintWindowAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_maint_windows_exporters() -> None:
    items = [MaintWindow(id=1, **{'name': 'Maintenance Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Maintenance.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Maintenance Record Alpha' in json_text
    assert "# Maintenance Export" in md_text
