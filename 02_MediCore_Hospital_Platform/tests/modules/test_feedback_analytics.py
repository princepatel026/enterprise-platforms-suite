"""Analytics and exporter tests for Patient Feedback."""
from __future__ import annotations

from app.analytics.metrics.feedback import PatientFeedbackAnalytics
from app.domain.models.feedback import PatientFeedback
from app.infrastructure.exporters.feedback import export_csv, export_json, export_markdown


def test_feedback_analytics_summary_and_buckets() -> None:
    items = [
        PatientFeedback(id=1, **{'name': 'Patient Feedback Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Patient Feedback.'}),
        PatientFeedback(id=2, **{'name': 'Patient Feedback Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Patient Feedback.'}),
    ]
    summary = PatientFeedbackAnalytics.summarize(items)
    assert summary["module"] == "feedback"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = PatientFeedbackAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PatientFeedbackAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PatientFeedbackAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_feedback_exporters() -> None:
    items = [PatientFeedback(id=1, **{'name': 'Patient Feedback Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Patient Feedback.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Patient Feedback Record Alpha' in json_text
    assert "# Patient Feedback Export" in md_text
