"""Analytics and exporter tests for Trailers."""
from __future__ import annotations

from app.analytics.metrics.trailers import TrailerUnitAnalytics
from app.domain.models.trailers import TrailerUnit
from app.infrastructure.exporters.trailers import export_csv, export_json, export_markdown


def test_trailers_analytics_summary_and_buckets() -> None:
    items = [
        TrailerUnit(id=1, **{'name': 'Trailers Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Trailers.'}),
        TrailerUnit(id=2, **{'name': 'Trailers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Trailers.'}),
    ]
    summary = TrailerUnitAnalytics.summarize(items)
    assert summary["module"] == "trailers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = TrailerUnitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TrailerUnitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TrailerUnitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_trailers_exporters() -> None:
    items = [TrailerUnit(id=1, **{'name': 'Trailers Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Trailers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Trailers Record Alpha' in json_text
    assert "# Trailers Export" in md_text
