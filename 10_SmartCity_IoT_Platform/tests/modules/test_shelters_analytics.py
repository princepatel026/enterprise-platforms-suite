"""Analytics and exporter tests for Shelters."""
from __future__ import annotations

from app.analytics.metrics.shelters import PublicShelterAnalytics
from app.domain.models.shelters import PublicShelter
from app.infrastructure.exporters.shelters import export_csv, export_json, export_markdown


def test_shelters_analytics_summary_and_buckets() -> None:
    items = [
        PublicShelter(id=1, **{'name': 'Shelters Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Shelters.'}),
        PublicShelter(id=2, **{'name': 'Shelters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Shelters.'}),
    ]
    summary = PublicShelterAnalytics.summarize(items)
    assert summary["module"] == "shelters"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = PublicShelterAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PublicShelterAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PublicShelterAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_shelters_exporters() -> None:
    items = [PublicShelter(id=1, **{'name': 'Shelters Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Shelters.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Shelters Record Alpha' in json_text
    assert "# Shelters Export" in md_text
