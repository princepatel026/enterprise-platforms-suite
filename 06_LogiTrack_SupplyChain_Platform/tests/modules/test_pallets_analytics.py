"""Analytics and exporter tests for Pallets."""
from __future__ import annotations

from app.analytics.metrics.pallets import PalletLoadAnalytics
from app.domain.models.pallets import PalletLoad
from app.infrastructure.exporters.pallets import export_csv, export_json, export_markdown


def test_pallets_analytics_summary_and_buckets() -> None:
    items = [
        PalletLoad(id=1, **{'name': 'Pallets Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Pallets.'}),
        PalletLoad(id=2, **{'name': 'Pallets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Pallets.'}),
    ]
    summary = PalletLoadAnalytics.summarize(items)
    assert summary["module"] == "pallets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = PalletLoadAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PalletLoadAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PalletLoadAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_pallets_exporters() -> None:
    items = [PalletLoad(id=1, **{'name': 'Pallets Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Pallets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Pallets Record Alpha' in json_text
    assert "# Pallets Export" in md_text
