"""Analytics and exporter tests for Coupons."""
from __future__ import annotations

from app.analytics.metrics.coupons import CouponCodeAnalytics
from app.domain.models.coupons import CouponCode
from app.infrastructure.exporters.coupons import export_csv, export_json, export_markdown


def test_coupons_analytics_summary_and_buckets() -> None:
    items = [
        CouponCode(id=1, **{'name': 'Coupons Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Coupons.'}),
        CouponCode(id=2, **{'name': 'Coupons Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Coupons.'}),
    ]
    summary = CouponCodeAnalytics.summarize(items)
    assert summary["module"] == "coupons"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = CouponCodeAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CouponCodeAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CouponCodeAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_coupons_exporters() -> None:
    items = [CouponCode(id=1, **{'name': 'Coupons Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Coupons.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Coupons Record Alpha' in json_text
    assert "# Coupons Export" in md_text
