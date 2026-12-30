"""Analytics and exporter tests for Reservoirs."""
from __future__ import annotations

from app.analytics.metrics.reservoirs import ReservoirLevelAnalytics
from app.domain.models.reservoirs import ReservoirLevel
from app.infrastructure.exporters.reservoirs import export_csv, export_json, export_markdown


def test_reservoirs_analytics_summary_and_buckets() -> None:
    items = [
        ReservoirLevel(id=1, **{'name': 'Reservoirs Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Reservoirs.'}),
        ReservoirLevel(id=2, **{'name': 'Reservoirs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Reservoirs.'}),
    ]
    summary = ReservoirLevelAnalytics.summarize(items)
    assert summary["module"] == "reservoirs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = ReservoirLevelAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReservoirLevelAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReservoirLevelAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_reservoirs_exporters() -> None:
    items = [ReservoirLevel(id=1, **{'name': 'Reservoirs Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Reservoirs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Reservoirs Record Alpha' in json_text
    assert "# Reservoirs Export" in md_text
