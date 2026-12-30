"""Analytics and exporter tests for Rollbacks."""
from __future__ import annotations

from app.analytics.metrics.rollbacks import RollbackEventAnalytics
from app.domain.models.rollbacks import RollbackEvent
from app.infrastructure.exporters.rollbacks import export_csv, export_json, export_markdown


def test_rollbacks_analytics_summary_and_buckets() -> None:
    items = [
        RollbackEvent(id=1, **{'name': 'Rollbacks Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Rollbacks.'}),
        RollbackEvent(id=2, **{'name': 'Rollbacks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Rollbacks.'}),
    ]
    summary = RollbackEventAnalytics.summarize(items)
    assert summary["module"] == "rollbacks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = RollbackEventAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RollbackEventAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RollbackEventAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_rollbacks_exporters() -> None:
    items = [RollbackEvent(id=1, **{'name': 'Rollbacks Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Rollbacks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Rollbacks Record Alpha' in json_text
    assert "# Rollbacks Export" in md_text
