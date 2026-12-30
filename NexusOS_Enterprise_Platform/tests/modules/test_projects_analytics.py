"""Analytics and exporter tests for Project Portfolio."""
from __future__ import annotations

from app.analytics.metrics.projects import ProjectRecordAnalytics
from app.domain.models.projects import ProjectRecord
from app.infrastructure.exporters.projects import export_csv, export_json, export_markdown


def test_projects_analytics_summary_and_buckets() -> None:
    items = [
        ProjectRecord(id=1, **{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'}),
        ProjectRecord(id=2, **{'name': 'Mobile Companion', 'category': 'mobile', 'status': 'planning', 'progress_pct': 15, 'team_size': 2, 'target_pct': 100, 'priority': 3, 'notes': 'Discovery phase'}),
    ]
    summary = ProjectRecordAnalytics.summarize(items)
    assert summary["module"] == "projects"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = ProjectRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProjectRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProjectRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_projects_exporters() -> None:
    items = [ProjectRecord(id=1, **{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'NexusOS Core' in json_text
    assert "# Project Portfolio Export" in md_text
