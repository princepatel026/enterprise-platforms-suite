"""Analytics and exporter tests for Quizzes."""
from __future__ import annotations

from app.analytics.metrics.quizzes import QuizSessionAnalytics
from app.domain.models.quizzes import QuizSession
from app.infrastructure.exporters.quizzes import export_csv, export_json, export_markdown


def test_quizzes_analytics_summary_and_buckets() -> None:
    items = [
        QuizSession(id=1, **{'name': 'Quizzes Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Quizzes.'}),
        QuizSession(id=2, **{'name': 'Quizzes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Quizzes.'}),
    ]
    summary = QuizSessionAnalytics.summarize(items)
    assert summary["module"] == "quizzes"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = QuizSessionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = QuizSessionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = QuizSessionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_quizzes_exporters() -> None:
    items = [QuizSession(id=1, **{'name': 'Quizzes Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Quizzes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Quizzes Record Alpha' in json_text
    assert "# Quizzes Export" in md_text
