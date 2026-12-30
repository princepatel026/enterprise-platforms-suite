"""Analytics and exporter tests for Services."""
from __future__ import annotations

from app.analytics.metrics.services import MicroServiceAnalytics
from app.domain.models.services import MicroService
from app.infrastructure.exporters.services import export_csv, export_json, export_markdown


def test_services_analytics_summary_and_buckets() -> None:
    items = [
        MicroService(id=1, **{'name': 'Services Record Alpha', 'category': 'runtime', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Services.'}),
        MicroService(id=2, **{'name': 'Services Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Services.'}),
    ]
    summary = MicroServiceAnalytics.summarize(items)
    assert summary["module"] == "services"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = MicroServiceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MicroServiceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MicroServiceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_services_exporters() -> None:
    items = [MicroService(id=1, **{'name': 'Services Record Alpha', 'category': 'runtime', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Services.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Services Record Alpha' in json_text
    assert "# Services Export" in md_text
