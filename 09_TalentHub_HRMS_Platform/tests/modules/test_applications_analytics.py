"""Analytics and exporter tests for Applications."""
from __future__ import annotations

from app.analytics.metrics.applications import JobApplicationAnalytics
from app.domain.models.applications import JobApplication
from app.infrastructure.exporters.applications import export_csv, export_json, export_markdown


def test_applications_analytics_summary_and_buckets() -> None:
    items = [
        JobApplication(id=1, **{'name': 'Applications Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Applications.'}),
        JobApplication(id=2, **{'name': 'Applications Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Applications.'}),
    ]
    summary = JobApplicationAnalytics.summarize(items)
    assert summary["module"] == "applications"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = JobApplicationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = JobApplicationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = JobApplicationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_applications_exporters() -> None:
    items = [JobApplication(id=1, **{'name': 'Applications Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Applications.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Applications Record Alpha' in json_text
    assert "# Applications Export" in md_text
