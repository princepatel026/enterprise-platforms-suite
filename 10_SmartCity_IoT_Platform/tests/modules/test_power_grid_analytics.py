"""Analytics and exporter tests for Power Grid."""
from __future__ import annotations

from app.analytics.metrics.power_grid import GridSubstationAnalytics
from app.domain.models.power_grid import GridSubstation
from app.infrastructure.exporters.power_grid import export_csv, export_json, export_markdown


def test_power_grid_analytics_summary_and_buckets() -> None:
    items = [
        GridSubstation(id=1, **{'name': 'Power Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Power Grid.'}),
        GridSubstation(id=2, **{'name': 'Power Grid Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Power Grid.'}),
    ]
    summary = GridSubstationAnalytics.summarize(items)
    assert summary["module"] == "power_grid"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = GridSubstationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = GridSubstationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = GridSubstationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_power_grid_exporters() -> None:
    items = [GridSubstation(id=1, **{'name': 'Power Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Power Grid.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Power Grid Record Alpha' in json_text
    assert "# Power Grid Export" in md_text
