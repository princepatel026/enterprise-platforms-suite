"""Analytics and exporter tests for Quiz Bank."""
from __future__ import annotations

from app.analytics.metrics.quizzes import QuizRecordAnalytics
from app.domain.models.quizzes import QuizRecord
from app.infrastructure.exporters.quizzes import export_csv, export_json, export_markdown


def test_quizzes_analytics_summary_and_buckets() -> None:
    items = [
        QuizRecord(id=1, **{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'}),
        QuizRecord(id=2, **{'name': 'Security Basics Quiz', 'category': 'security', 'status': 'attempted', 'score_pct': 68, 'attempts': 1, 'pass_pct': 75, 'priority': 1, 'notes': 'Review OWASP Top 10'}),
    ]
    summary = QuizRecordAnalytics.summarize(items)
    assert summary["module"] == "quizzes"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 160
    assert isinstance(summary["status_breakdown"], dict)
    top = QuizRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = QuizRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = QuizRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_quizzes_exporters() -> None:
    items = [QuizRecord(id=1, **{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'REST API Design Quiz' in json_text
    assert "# Quiz Bank Export" in md_text
