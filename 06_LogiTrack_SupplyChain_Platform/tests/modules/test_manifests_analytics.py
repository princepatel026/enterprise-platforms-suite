"""Analytics and exporter tests for Manifests."""
from __future__ import annotations

from app.analytics.metrics.manifests import CargoManifestAnalytics
from app.domain.models.manifests import CargoManifest
from app.infrastructure.exporters.manifests import export_csv, export_json, export_markdown


def test_manifests_analytics_summary_and_buckets() -> None:
    items = [
        CargoManifest(id=1, **{'name': 'Manifests Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Manifests.'}),
        CargoManifest(id=2, **{'name': 'Manifests Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Manifests.'}),
    ]
    summary = CargoManifestAnalytics.summarize(items)
    assert summary["module"] == "manifests"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = CargoManifestAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CargoManifestAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CargoManifestAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_manifests_exporters() -> None:
    items = [CargoManifest(id=1, **{'name': 'Manifests Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Manifests.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Manifests Record Alpha' in json_text
    assert "# Manifests Export" in md_text
