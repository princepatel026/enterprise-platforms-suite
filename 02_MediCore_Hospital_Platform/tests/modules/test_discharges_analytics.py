"""Analytics and exporter tests for Discharges."""
from __future__ import annotations

from app.analytics.metrics.discharges import DischargePlanAnalytics
from app.domain.models.discharges import DischargePlan
from app.infrastructure.exporters.discharges import export_csv, export_json, export_markdown


def test_discharges_analytics_summary_and_buckets() -> None:
    items = [
        DischargePlan(id=1, **{'name': 'Discharges Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Discharges.'}),
        DischargePlan(id=2, **{'name': 'Discharges Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Discharges.'}),
    ]
    summary = DischargePlanAnalytics.summarize(items)
    assert summary["module"] == "discharges"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = DischargePlanAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DischargePlanAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DischargePlanAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_discharges_exporters() -> None:
    items = [DischargePlan(id=1, **{'name': 'Discharges Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Discharges.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Discharges Record Alpha' in json_text
    assert "# Discharges Export" in md_text
