"""Analytics and exporter tests for Access Reviews."""
from __future__ import annotations

from app.analytics.metrics.access_reviews import AccessReviewAnalytics
from app.domain.models.access_reviews import AccessReview
from app.infrastructure.exporters.access_reviews import export_csv, export_json, export_markdown


def test_access_reviews_analytics_summary_and_buckets() -> None:
    items = [
        AccessReview(id=1, **{'name': 'Access Reviews Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Access Reviews.'}),
        AccessReview(id=2, **{'name': 'Access Reviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Access Reviews.'}),
    ]
    summary = AccessReviewAnalytics.summarize(items)
    assert summary["module"] == "access_reviews"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = AccessReviewAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AccessReviewAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AccessReviewAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_access_reviews_exporters() -> None:
    items = [AccessReview(id=1, **{'name': 'Access Reviews Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Access Reviews.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Access Reviews Record Alpha' in json_text
    assert "# Access Reviews Export" in md_text
