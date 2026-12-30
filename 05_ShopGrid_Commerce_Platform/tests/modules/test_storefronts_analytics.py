"""Analytics and exporter tests for Storefronts."""
from __future__ import annotations

from app.analytics.metrics.storefronts import StorefrontAnalytics
from app.domain.models.storefronts import Storefront
from app.infrastructure.exporters.storefronts import export_csv, export_json, export_markdown


def test_storefronts_analytics_summary_and_buckets() -> None:
    items = [
        Storefront(id=1, **{'name': 'Storefronts Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Storefronts.'}),
        Storefront(id=2, **{'name': 'Storefronts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Storefronts.'}),
    ]
    summary = StorefrontAnalytics.summarize(items)
    assert summary["module"] == "storefronts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = StorefrontAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = StorefrontAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = StorefrontAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_storefronts_exporters() -> None:
    items = [Storefront(id=1, **{'name': 'Storefronts Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Storefronts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Storefronts Record Alpha' in json_text
    assert "# Storefronts Export" in md_text
