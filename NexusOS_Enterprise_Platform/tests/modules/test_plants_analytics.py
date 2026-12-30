"""Analytics and exporter tests for Plant Care Schedule."""
from __future__ import annotations

from app.analytics.metrics.plants import PlantCareAnalytics
from app.domain.models.plants import PlantCare
from app.infrastructure.exporters.plants import export_csv, export_json, export_markdown


def test_plants_analytics_summary_and_buckets() -> None:
    items = [
        PlantCare(id=1, **{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'}),
        PlantCare(id=2, **{'name': 'Snake Plant', 'category': 'succulent', 'status': 'needs_water', 'days_since_water': 14, 'health_score': 8, 'interval_days': 14, 'priority': 3, 'notes': 'Bedroom corner'}),
    ]
    summary = PlantCareAnalytics.summarize(items)
    assert summary["module"] == "plants"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 18
    assert isinstance(summary["status_breakdown"], dict)
    top = PlantCareAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PlantCareAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PlantCareAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_plants_exporters() -> None:
    items = [PlantCare(id=1, **{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Monstera Deliciosa' in json_text
    assert "# Plant Care Schedule Export" in md_text
