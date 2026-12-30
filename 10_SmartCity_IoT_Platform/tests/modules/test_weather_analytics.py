"""Analytics and exporter tests for Weather Nodes."""
from __future__ import annotations

from app.analytics.metrics.weather import WeatherNodeAnalytics
from app.domain.models.weather import WeatherNode
from app.infrastructure.exporters.weather import export_csv, export_json, export_markdown


def test_weather_analytics_summary_and_buckets() -> None:
    items = [
        WeatherNode(id=1, **{'name': 'Weather Nodes Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Weather Nodes.'}),
        WeatherNode(id=2, **{'name': 'Weather Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Weather Nodes.'}),
    ]
    summary = WeatherNodeAnalytics.summarize(items)
    assert summary["module"] == "weather"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = WeatherNodeAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WeatherNodeAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WeatherNodeAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_weather_exporters() -> None:
    items = [WeatherNode(id=1, **{'name': 'Weather Nodes Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Weather Nodes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Weather Nodes Record Alpha' in json_text
    assert "# Weather Nodes Export" in md_text
