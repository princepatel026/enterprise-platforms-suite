"""Analytics and exporter tests for Interviews."""
from __future__ import annotations

from app.analytics.metrics.interviews import InterviewRoundAnalytics
from app.domain.models.interviews import InterviewRound
from app.infrastructure.exporters.interviews import export_csv, export_json, export_markdown


def test_interviews_analytics_summary_and_buckets() -> None:
    items = [
        InterviewRound(id=1, **{'name': 'Interviews Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Interviews.'}),
        InterviewRound(id=2, **{'name': 'Interviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Interviews.'}),
    ]
    summary = InterviewRoundAnalytics.summarize(items)
    assert summary["module"] == "interviews"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = InterviewRoundAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = InterviewRoundAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = InterviewRoundAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_interviews_exporters() -> None:
    items = [InterviewRound(id=1, **{'name': 'Interviews Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Interviews.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Interviews Record Alpha' in json_text
    assert "# Interviews Export" in md_text
