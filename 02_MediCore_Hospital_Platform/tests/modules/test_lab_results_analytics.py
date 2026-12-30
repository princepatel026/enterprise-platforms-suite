"""Analytics and exporter tests for Lab Results."""
from __future__ import annotations

from app.analytics.metrics.lab_results import LabResultAnalytics
from app.domain.models.lab_results import LabResult
from app.infrastructure.exporters.lab_results import export_csv, export_json, export_markdown


def test_lab_results_analytics_summary_and_buckets() -> None:
    items = [
        LabResult(id=1, **{'name': 'Lab Results Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Lab Results.'}),
        LabResult(id=2, **{'name': 'Lab Results Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Lab Results.'}),
    ]
    summary = LabResultAnalytics.summarize(items)
    assert summary["module"] == "lab_results"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = LabResultAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LabResultAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LabResultAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_lab_results_exporters() -> None:
    items = [LabResult(id=1, **{'name': 'Lab Results Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Lab Results.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Lab Results Record Alpha' in json_text
    assert "# Lab Results Export" in md_text
