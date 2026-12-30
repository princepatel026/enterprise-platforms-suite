"""Analytics and exporter tests for Student Clubs."""
from __future__ import annotations

from app.analytics.metrics.clubs import StudentClubAnalytics
from app.domain.models.clubs import StudentClub
from app.infrastructure.exporters.clubs import export_csv, export_json, export_markdown


def test_clubs_analytics_summary_and_buckets() -> None:
    items = [
        StudentClub(id=1, **{'name': 'Student Clubs Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Student Clubs.'}),
        StudentClub(id=2, **{'name': 'Student Clubs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Student Clubs.'}),
    ]
    summary = StudentClubAnalytics.summarize(items)
    assert summary["module"] == "clubs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = StudentClubAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = StudentClubAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = StudentClubAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_clubs_exporters() -> None:
    items = [StudentClub(id=1, **{'name': 'Student Clubs Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Student Clubs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Student Clubs Record Alpha' in json_text
    assert "# Student Clubs Export" in md_text
