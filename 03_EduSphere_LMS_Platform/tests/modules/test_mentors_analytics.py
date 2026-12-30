"""Analytics and exporter tests for Mentorships."""
from __future__ import annotations

from app.analytics.metrics.mentors import MentorMatchAnalytics
from app.domain.models.mentors import MentorMatch
from app.infrastructure.exporters.mentors import export_csv, export_json, export_markdown


def test_mentors_analytics_summary_and_buckets() -> None:
    items = [
        MentorMatch(id=1, **{'name': 'Mentorships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Mentorships.'}),
        MentorMatch(id=2, **{'name': 'Mentorships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Mentorships.'}),
    ]
    summary = MentorMatchAnalytics.summarize(items)
    assert summary["module"] == "mentors"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = MentorMatchAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MentorMatchAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MentorMatchAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_mentors_exporters() -> None:
    items = [MentorMatch(id=1, **{'name': 'Mentorships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Mentorships.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Mentorships Record Alpha' in json_text
    assert "# Mentorships Export" in md_text
