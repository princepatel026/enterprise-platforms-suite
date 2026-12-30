"""Analytics and exporter tests for Lab Orders."""
from __future__ import annotations

from app.analytics.metrics.lab_orders import LabOrderAnalytics
from app.domain.models.lab_orders import LabOrder
from app.infrastructure.exporters.lab_orders import export_csv, export_json, export_markdown


def test_lab_orders_analytics_summary_and_buckets() -> None:
    items = [
        LabOrder(id=1, **{'name': 'Lab Orders Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Lab Orders.'}),
        LabOrder(id=2, **{'name': 'Lab Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Lab Orders.'}),
    ]
    summary = LabOrderAnalytics.summarize(items)
    assert summary["module"] == "lab_orders"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = LabOrderAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LabOrderAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LabOrderAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_lab_orders_exporters() -> None:
    items = [LabOrder(id=1, **{'name': 'Lab Orders Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Lab Orders.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Lab Orders Record Alpha' in json_text
    assert "# Lab Orders Export" in md_text
