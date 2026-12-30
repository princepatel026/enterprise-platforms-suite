"""Analytics and exporter tests for Noise Levels."""
from __future__ import annotations

from app.analytics.metrics.noise_levels import NoiseMeterAnalytics
from app.domain.models.noise_levels import NoiseMeter
from app.infrastructure.exporters.noise_levels import export_csv, export_json, export_markdown


def test_noise_levels_analytics_summary_and_buckets() -> None:
    items = [
        NoiseMeter(id=1, **{'name': 'Noise Levels Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Noise Levels.'}),
        NoiseMeter(id=2, **{'name': 'Noise Levels Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Noise Levels.'}),
    ]
    summary = NoiseMeterAnalytics.summarize(items)
    assert summary["module"] == "noise_levels"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = NoiseMeterAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = NoiseMeterAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = NoiseMeterAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_noise_levels_exporters() -> None:
    items = [NoiseMeter(id=1, **{'name': 'Noise Levels Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Noise Levels.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Noise Levels Record Alpha' in json_text
    assert "# Noise Levels Export" in md_text
