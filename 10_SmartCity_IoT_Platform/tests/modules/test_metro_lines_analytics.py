"""Analytics and exporter tests for Metro Lines."""
from __future__ import annotations

from app.analytics.metrics.metro_lines import MetroLineAnalytics
from app.domain.models.metro_lines import MetroLine
from app.infrastructure.exporters.metro_lines import export_csv, export_json, export_markdown


def test_metro_lines_analytics_summary_and_buckets() -> None:
    items = [
        MetroLine(id=1, **{'name': 'Metro Lines Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Metro Lines.'}),
        MetroLine(id=2, **{'name': 'Metro Lines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Metro Lines.'}),
    ]
    summary = MetroLineAnalytics.summarize(items)
    assert summary["module"] == "metro_lines"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = MetroLineAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MetroLineAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MetroLineAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_metro_lines_exporters() -> None:
    items = [MetroLine(id=1, **{'name': 'Metro Lines Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Metro Lines.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Metro Lines Record Alpha' in json_text
    assert "# Metro Lines Export" in md_text
