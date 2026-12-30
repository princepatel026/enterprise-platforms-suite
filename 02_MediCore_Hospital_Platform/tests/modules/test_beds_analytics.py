"""Analytics and exporter tests for Beds."""
from __future__ import annotations

from app.analytics.metrics.beds import BedAllocationAnalytics
from app.domain.models.beds import BedAllocation
from app.infrastructure.exporters.beds import export_csv, export_json, export_markdown


def test_beds_analytics_summary_and_buckets() -> None:
    items = [
        BedAllocation(id=1, **{'name': 'Beds Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Beds.'}),
        BedAllocation(id=2, **{'name': 'Beds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Beds.'}),
    ]
    summary = BedAllocationAnalytics.summarize(items)
    assert summary["module"] == "beds"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = BedAllocationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BedAllocationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BedAllocationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_beds_exporters() -> None:
    items = [BedAllocation(id=1, **{'name': 'Beds Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Beds.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Beds Record Alpha' in json_text
    assert "# Beds Export" in md_text
