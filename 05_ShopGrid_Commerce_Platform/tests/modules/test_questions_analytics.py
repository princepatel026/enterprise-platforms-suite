"""Analytics and exporter tests for Product Q&A."""
from __future__ import annotations

from app.analytics.metrics.questions import ProductQaAnalytics
from app.domain.models.questions import ProductQa
from app.infrastructure.exporters.questions import export_csv, export_json, export_markdown


def test_questions_analytics_summary_and_buckets() -> None:
    items = [
        ProductQa(id=1, **{'name': 'Product Q&A Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Product Q&A.'}),
        ProductQa(id=2, **{'name': 'Product Q&A Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Product Q&A.'}),
    ]
    summary = ProductQaAnalytics.summarize(items)
    assert summary["module"] == "questions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = ProductQaAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProductQaAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProductQaAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_questions_exporters() -> None:
    items = [ProductQa(id=1, **{'name': 'Product Q&A Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Product Q&A.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Product Q&A Record Alpha' in json_text
    assert "# Product Q&A Export" in md_text
