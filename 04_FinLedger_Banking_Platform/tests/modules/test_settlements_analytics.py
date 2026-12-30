"""Analytics and exporter tests for Settlements."""
from __future__ import annotations

from app.analytics.metrics.settlements import SettlementRunAnalytics
from app.domain.models.settlements import SettlementRun
from app.infrastructure.exporters.settlements import export_csv, export_json, export_markdown


def test_settlements_analytics_summary_and_buckets() -> None:
    items = [
        SettlementRun(id=1, **{'name': 'Settlements Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Settlements.'}),
        SettlementRun(id=2, **{'name': 'Settlements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Settlements.'}),
    ]
    summary = SettlementRunAnalytics.summarize(items)
    assert summary["module"] == "settlements"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = SettlementRunAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SettlementRunAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SettlementRunAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_settlements_exporters() -> None:
    items = [SettlementRun(id=1, **{'name': 'Settlements Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Settlements.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Settlements Record Alpha' in json_text
    assert "# Settlements Export" in md_text
