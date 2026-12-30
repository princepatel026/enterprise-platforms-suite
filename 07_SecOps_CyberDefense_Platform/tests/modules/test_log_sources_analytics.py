"""Analytics and exporter tests for Log Sources."""
from __future__ import annotations

from app.analytics.metrics.log_sources import LogSourceAnalytics
from app.domain.models.log_sources import LogSource
from app.infrastructure.exporters.log_sources import export_csv, export_json, export_markdown


def test_log_sources_analytics_summary_and_buckets() -> None:
    items = [
        LogSource(id=1, **{'name': 'Log Sources Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Log Sources.'}),
        LogSource(id=2, **{'name': 'Log Sources Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Log Sources.'}),
    ]
    summary = LogSourceAnalytics.summarize(items)
    assert summary["module"] == "log_sources"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = LogSourceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LogSourceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LogSourceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_log_sources_exporters() -> None:
    items = [LogSource(id=1, **{'name': 'Log Sources Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Log Sources.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Log Sources Record Alpha' in json_text
    assert "# Log Sources Export" in md_text
