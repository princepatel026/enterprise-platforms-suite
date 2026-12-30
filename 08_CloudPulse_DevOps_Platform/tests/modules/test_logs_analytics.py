"""Analytics and exporter tests for Log Streams."""
from __future__ import annotations

from app.analytics.metrics.logs import LogStreamAnalytics
from app.domain.models.logs import LogStream
from app.infrastructure.exporters.logs import export_csv, export_json, export_markdown


def test_logs_analytics_summary_and_buckets() -> None:
    items = [
        LogStream(id=1, **{'name': 'Log Streams Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Log Streams.'}),
        LogStream(id=2, **{'name': 'Log Streams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Log Streams.'}),
    ]
    summary = LogStreamAnalytics.summarize(items)
    assert summary["module"] == "logs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = LogStreamAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LogStreamAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LogStreamAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_logs_exporters() -> None:
    items = [LogStream(id=1, **{'name': 'Log Streams Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Log Streams.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Log Streams Record Alpha' in json_text
    assert "# Log Streams Export" in md_text
