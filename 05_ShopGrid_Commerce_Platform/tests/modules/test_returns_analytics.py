"""Analytics and exporter tests for Returns (RMA)."""
from __future__ import annotations

from app.analytics.metrics.returns import ReturnAuthAnalytics
from app.domain.models.returns import ReturnAuth
from app.infrastructure.exporters.returns import export_csv, export_json, export_markdown


def test_returns_analytics_summary_and_buckets() -> None:
    items = [
        ReturnAuth(id=1, **{'name': 'Returns (RMA) Record Alpha', 'category': 'support', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Returns (RMA).'}),
        ReturnAuth(id=2, **{'name': 'Returns (RMA) Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Returns (RMA).'}),
    ]
    summary = ReturnAuthAnalytics.summarize(items)
    assert summary["module"] == "returns"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = ReturnAuthAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReturnAuthAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReturnAuthAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_returns_exporters() -> None:
    items = [ReturnAuth(id=1, **{'name': 'Returns (RMA) Record Alpha', 'category': 'support', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Returns (RMA).'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Returns (RMA) Record Alpha' in json_text
    assert "# Returns (RMA) Export" in md_text
