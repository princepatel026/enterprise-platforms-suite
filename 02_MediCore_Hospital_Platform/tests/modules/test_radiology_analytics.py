"""Analytics and exporter tests for Radiology."""
from __future__ import annotations

from app.analytics.metrics.radiology import RadiologyScanAnalytics
from app.domain.models.radiology import RadiologyScan
from app.infrastructure.exporters.radiology import export_csv, export_json, export_markdown


def test_radiology_analytics_summary_and_buckets() -> None:
    items = [
        RadiologyScan(id=1, **{'name': 'Radiology Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Radiology.'}),
        RadiologyScan(id=2, **{'name': 'Radiology Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Radiology.'}),
    ]
    summary = RadiologyScanAnalytics.summarize(items)
    assert summary["module"] == "radiology"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = RadiologyScanAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RadiologyScanAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RadiologyScanAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_radiology_exporters() -> None:
    items = [RadiologyScan(id=1, **{'name': 'Radiology Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Radiology.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Radiology Record Alpha' in json_text
    assert "# Radiology Export" in md_text
