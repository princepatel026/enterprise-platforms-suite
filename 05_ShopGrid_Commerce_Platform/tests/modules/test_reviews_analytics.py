"""Analytics and exporter tests for Reviews."""
from __future__ import annotations

from app.analytics.metrics.reviews import ProductReviewAnalytics
from app.domain.models.reviews import ProductReview
from app.infrastructure.exporters.reviews import export_csv, export_json, export_markdown


def test_reviews_analytics_summary_and_buckets() -> None:
    items = [
        ProductReview(id=1, **{'name': 'Reviews Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Reviews.'}),
        ProductReview(id=2, **{'name': 'Reviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Reviews.'}),
    ]
    summary = ProductReviewAnalytics.summarize(items)
    assert summary["module"] == "reviews"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = ProductReviewAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProductReviewAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProductReviewAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_reviews_exporters() -> None:
    items = [ProductReview(id=1, **{'name': 'Reviews Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Reviews.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Reviews Record Alpha' in json_text
    assert "# Reviews Export" in md_text
