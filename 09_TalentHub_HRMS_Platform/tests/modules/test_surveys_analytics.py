"""Analytics and exporter tests for Pulse Surveys."""
from __future__ import annotations

from app.analytics.metrics.surveys import PulseSurveyAnalytics
from app.domain.models.surveys import PulseSurvey
from app.infrastructure.exporters.surveys import export_csv, export_json, export_markdown


def test_surveys_analytics_summary_and_buckets() -> None:
    items = [
        PulseSurvey(id=1, **{'name': 'Pulse Surveys Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Pulse Surveys.'}),
        PulseSurvey(id=2, **{'name': 'Pulse Surveys Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Pulse Surveys.'}),
    ]
    summary = PulseSurveyAnalytics.summarize(items)
    assert summary["module"] == "surveys"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = PulseSurveyAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PulseSurveyAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PulseSurveyAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_surveys_exporters() -> None:
    items = [PulseSurvey(id=1, **{'name': 'Pulse Surveys Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Pulse Surveys.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Pulse Surveys Record Alpha' in json_text
    assert "# Pulse Surveys Export" in md_text
