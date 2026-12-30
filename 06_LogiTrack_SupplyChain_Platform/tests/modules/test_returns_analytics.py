"""Analytics and exporter tests for Reverse Logistics."""
from __future__ import annotations

from app.analytics.metrics.returns import ReverseLoadAnalytics
from app.domain.models.returns import ReverseLoad
from app.infrastructure.exporters.returns import export_csv, export_json, export_markdown


def test_returns_analytics_summary_and_buckets() -> None:
    items = [
        ReverseLoad(id=1, **{'name': 'Reverse Logistics Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Reverse Logistics.'}),
        ReverseLoad(id=2, **{'name': 'Reverse Logistics Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Reverse Logistics.'}),
    ]
    summary = ReverseLoadAnalytics.summarize(items)
    assert summary["module"] == "returns"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = ReverseLoadAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReverseLoadAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReverseLoadAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_returns_exporters() -> None:
    items = [ReverseLoad(id=1, **{'name': 'Reverse Logistics Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Reverse Logistics.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Reverse Logistics Record Alpha' in json_text
    assert "# Reverse Logistics Export" in md_text
