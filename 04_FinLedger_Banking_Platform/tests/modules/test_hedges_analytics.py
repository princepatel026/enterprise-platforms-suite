"""Analytics and exporter tests for FX Hedges."""
from __future__ import annotations

from app.analytics.metrics.hedges import FxHedgeAnalytics
from app.domain.models.hedges import FxHedge
from app.infrastructure.exporters.hedges import export_csv, export_json, export_markdown


def test_hedges_analytics_summary_and_buckets() -> None:
    items = [
        FxHedge(id=1, **{'name': 'FX Hedges Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for FX Hedges.'}),
        FxHedge(id=2, **{'name': 'FX Hedges Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for FX Hedges.'}),
    ]
    summary = FxHedgeAnalytics.summarize(items)
    assert summary["module"] == "hedges"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = FxHedgeAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FxHedgeAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FxHedgeAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_hedges_exporters() -> None:
    items = [FxHedge(id=1, **{'name': 'FX Hedges Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for FX Hedges.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'FX Hedges Record Alpha' in json_text
    assert "# FX Hedges Export" in md_text
