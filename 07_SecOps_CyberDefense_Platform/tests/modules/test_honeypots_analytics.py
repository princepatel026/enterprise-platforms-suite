"""Analytics and exporter tests for Decoy Logs."""
from __future__ import annotations

from app.analytics.metrics.honeypots import DecoyEventAnalytics
from app.domain.models.honeypots import DecoyEvent
from app.infrastructure.exporters.honeypots import export_csv, export_json, export_markdown


def test_honeypots_analytics_summary_and_buckets() -> None:
    items = [
        DecoyEvent(id=1, **{'name': 'Decoy Logs Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Decoy Logs.'}),
        DecoyEvent(id=2, **{'name': 'Decoy Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Decoy Logs.'}),
    ]
    summary = DecoyEventAnalytics.summarize(items)
    assert summary["module"] == "honeypots"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = DecoyEventAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DecoyEventAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DecoyEventAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_honeypots_exporters() -> None:
    items = [DecoyEvent(id=1, **{'name': 'Decoy Logs Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Decoy Logs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Decoy Logs Record Alpha' in json_text
    assert "# Decoy Logs Export" in md_text
