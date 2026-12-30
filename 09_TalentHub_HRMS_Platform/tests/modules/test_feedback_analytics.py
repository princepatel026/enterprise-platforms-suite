"""Analytics and exporter tests for 360 Feedback."""
from __future__ import annotations

from app.analytics.metrics.feedback import PeerFeedbackAnalytics
from app.domain.models.feedback import PeerFeedback
from app.infrastructure.exporters.feedback import export_csv, export_json, export_markdown


def test_feedback_analytics_summary_and_buckets() -> None:
    items = [
        PeerFeedback(id=1, **{'name': '360 Feedback Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for 360 Feedback.'}),
        PeerFeedback(id=2, **{'name': '360 Feedback Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for 360 Feedback.'}),
    ]
    summary = PeerFeedbackAnalytics.summarize(items)
    assert summary["module"] == "feedback"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = PeerFeedbackAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PeerFeedbackAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PeerFeedbackAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_feedback_exporters() -> None:
    items = [PeerFeedback(id=1, **{'name': '360 Feedback Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for 360 Feedback.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert '360 Feedback Record Alpha' in json_text
    assert "# 360 Feedback Export" in md_text
