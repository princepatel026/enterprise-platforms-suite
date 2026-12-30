"""Analytics and exporter tests for Refunds."""
from __future__ import annotations

from app.analytics.metrics.refunds import RefundRequestAnalytics
from app.domain.models.refunds import RefundRequest
from app.infrastructure.exporters.refunds import export_csv, export_json, export_markdown


def test_refunds_analytics_summary_and_buckets() -> None:
    items = [
        RefundRequest(id=1, **{'name': 'Refunds Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Refunds.'}),
        RefundRequest(id=2, **{'name': 'Refunds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Refunds.'}),
    ]
    summary = RefundRequestAnalytics.summarize(items)
    assert summary["module"] == "refunds"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = RefundRequestAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RefundRequestAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RefundRequestAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_refunds_exporters() -> None:
    items = [RefundRequest(id=1, **{'name': 'Refunds Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Refunds.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Refunds Record Alpha' in json_text
    assert "# Refunds Export" in md_text
