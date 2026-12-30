"""Analytics and exporter tests for Lab Sessions."""
from __future__ import annotations

from app.analytics.metrics.labs import LabSessionAnalytics
from app.domain.models.labs import LabSession
from app.infrastructure.exporters.labs import export_csv, export_json, export_markdown


def test_labs_analytics_summary_and_buckets() -> None:
    items = [
        LabSession(id=1, **{'name': 'Lab Sessions Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Lab Sessions.'}),
        LabSession(id=2, **{'name': 'Lab Sessions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Lab Sessions.'}),
    ]
    summary = LabSessionAnalytics.summarize(items)
    assert summary["module"] == "labs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = LabSessionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LabSessionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LabSessionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_labs_exporters() -> None:
    items = [LabSession(id=1, **{'name': 'Lab Sessions Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Lab Sessions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Lab Sessions Record Alpha' in json_text
    assert "# Lab Sessions Export" in md_text
