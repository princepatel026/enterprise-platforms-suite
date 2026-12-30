"""Analytics and exporter tests for Uptime Monitor."""
from __future__ import annotations

from app.analytics.metrics.uptime_checks import UptimeCheckAnalytics
from app.domain.models.uptime_checks import UptimeCheck
from app.infrastructure.exporters.uptime_checks import export_csv, export_json, export_markdown


def test_uptime_checks_analytics_summary_and_buckets() -> None:
    items = [
        UptimeCheck(id=1, **{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'}),
        UptimeCheck(id=2, **{'name': 'Docs Static Site', 'category': 'web', 'status': 'up', 'latency_ms': 19, 'checks_passed': 1440, 'sla_ms': 300, 'priority': 3, 'notes': 'CDN edge'}),
    ]
    summary = UptimeCheckAnalytics.summarize(items)
    assert summary["module"] == "uptime_checks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 61
    assert isinstance(summary["status_breakdown"], dict)
    top = UptimeCheckAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = UptimeCheckAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = UptimeCheckAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_uptime_checks_exporters() -> None:
    items = [UptimeCheck(id=1, **{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Primary API Gateway' in json_text
    assert "# Uptime Monitor Export" in md_text
