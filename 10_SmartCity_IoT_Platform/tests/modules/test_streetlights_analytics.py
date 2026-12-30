"""Analytics and exporter tests for Streetlights."""
from __future__ import annotations

from app.analytics.metrics.streetlights import SmartLightAnalytics
from app.domain.models.streetlights import SmartLight
from app.infrastructure.exporters.streetlights import export_csv, export_json, export_markdown


def test_streetlights_analytics_summary_and_buckets() -> None:
    items = [
        SmartLight(id=1, **{'name': 'Streetlights Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Streetlights.'}),
        SmartLight(id=2, **{'name': 'Streetlights Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Streetlights.'}),
    ]
    summary = SmartLightAnalytics.summarize(items)
    assert summary["module"] == "streetlights"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = SmartLightAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SmartLightAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SmartLightAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_streetlights_exporters() -> None:
    items = [SmartLight(id=1, **{'name': 'Streetlights Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Streetlights.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Streetlights Record Alpha' in json_text
    assert "# Streetlights Export" in md_text
