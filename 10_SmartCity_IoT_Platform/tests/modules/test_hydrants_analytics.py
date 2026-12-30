"""Analytics and exporter tests for Fire Hydrants."""
from __future__ import annotations

from app.analytics.metrics.hydrants import FireHydrantAnalytics
from app.domain.models.hydrants import FireHydrant
from app.infrastructure.exporters.hydrants import export_csv, export_json, export_markdown


def test_hydrants_analytics_summary_and_buckets() -> None:
    items = [
        FireHydrant(id=1, **{'name': 'Fire Hydrants Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Fire Hydrants.'}),
        FireHydrant(id=2, **{'name': 'Fire Hydrants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Fire Hydrants.'}),
    ]
    summary = FireHydrantAnalytics.summarize(items)
    assert summary["module"] == "hydrants"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = FireHydrantAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FireHydrantAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FireHydrantAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_hydrants_exporters() -> None:
    items = [FireHydrant(id=1, **{'name': 'Fire Hydrants Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Fire Hydrants.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Fire Hydrants Record Alpha' in json_text
    assert "# Fire Hydrants Export" in md_text
