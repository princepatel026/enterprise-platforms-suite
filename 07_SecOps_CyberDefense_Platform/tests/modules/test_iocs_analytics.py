"""Analytics and exporter tests for IOC Feeds."""
from __future__ import annotations

from app.analytics.metrics.iocs import IndicatorIocAnalytics
from app.domain.models.iocs import IndicatorIoc
from app.infrastructure.exporters.iocs import export_csv, export_json, export_markdown


def test_iocs_analytics_summary_and_buckets() -> None:
    items = [
        IndicatorIoc(id=1, **{'name': 'IOC Feeds Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for IOC Feeds.'}),
        IndicatorIoc(id=2, **{'name': 'IOC Feeds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for IOC Feeds.'}),
    ]
    summary = IndicatorIocAnalytics.summarize(items)
    assert summary["module"] == "iocs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = IndicatorIocAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IndicatorIocAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IndicatorIocAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_iocs_exporters() -> None:
    items = [IndicatorIoc(id=1, **{'name': 'IOC Feeds Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for IOC Feeds.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'IOC Feeds Record Alpha' in json_text
    assert "# IOC Feeds Export" in md_text
