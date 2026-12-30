"""Analytics and exporter tests for Transport."""
from __future__ import annotations

from app.analytics.metrics.transport import CampusBusAnalytics
from app.domain.models.transport import CampusBus
from app.infrastructure.exporters.transport import export_csv, export_json, export_markdown


def test_transport_analytics_summary_and_buckets() -> None:
    items = [
        CampusBus(id=1, **{'name': 'Transport Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Transport.'}),
        CampusBus(id=2, **{'name': 'Transport Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Transport.'}),
    ]
    summary = CampusBusAnalytics.summarize(items)
    assert summary["module"] == "transport"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = CampusBusAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CampusBusAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CampusBusAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_transport_exporters() -> None:
    items = [CampusBus(id=1, **{'name': 'Transport Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Transport.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Transport Record Alpha' in json_text
    assert "# Transport Export" in md_text
