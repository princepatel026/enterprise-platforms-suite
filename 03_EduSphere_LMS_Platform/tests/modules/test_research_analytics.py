"""Analytics and exporter tests for Research Papers."""
from __future__ import annotations

from app.analytics.metrics.research import ResearchPaperAnalytics
from app.domain.models.research import ResearchPaper
from app.infrastructure.exporters.research import export_csv, export_json, export_markdown


def test_research_analytics_summary_and_buckets() -> None:
    items = [
        ResearchPaper(id=1, **{'name': 'Research Papers Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Research Papers.'}),
        ResearchPaper(id=2, **{'name': 'Research Papers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Research Papers.'}),
    ]
    summary = ResearchPaperAnalytics.summarize(items)
    assert summary["module"] == "research"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = ResearchPaperAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ResearchPaperAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ResearchPaperAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_research_exporters() -> None:
    items = [ResearchPaper(id=1, **{'name': 'Research Papers Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Research Papers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Research Papers Record Alpha' in json_text
    assert "# Research Papers Export" in md_text
