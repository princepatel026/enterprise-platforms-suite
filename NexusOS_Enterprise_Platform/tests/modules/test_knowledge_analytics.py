"""Analytics and exporter tests for Knowledge Base."""
from __future__ import annotations

from app.analytics.metrics.knowledge import ArticleAnalytics
from app.domain.models.knowledge import Article
from app.infrastructure.exporters.knowledge import export_csv, export_json, export_markdown


def test_knowledge_analytics_summary_and_buckets() -> None:
    items = [
        Article(id=1, **{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'}),
        Article(id=2, **{'name': 'Release Checklist', 'category': 'engineering', 'status': 'reviewed', 'view_count': 64, 'helpful_votes': 11, 'target_views': 80, 'priority': 2, 'notes': 'Verify CI green'}),
    ]
    summary = ArticleAnalytics.summarize(items)
    assert summary["module"] == "knowledge"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 218
    assert isinstance(summary["status_breakdown"], dict)
    top = ArticleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ArticleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ArticleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_knowledge_exporters() -> None:
    items = [Article(id=1, **{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Onboarding Runbook' in json_text
    assert "# Knowledge Base Export" in md_text
