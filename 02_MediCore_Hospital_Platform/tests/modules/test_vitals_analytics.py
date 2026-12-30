"""Analytics and exporter tests for Vitals Monitor."""
from __future__ import annotations

from app.analytics.metrics.vitals import VitalsLogAnalytics
from app.domain.models.vitals import VitalsLog
from app.infrastructure.exporters.vitals import export_csv, export_json, export_markdown


def test_vitals_analytics_summary_and_buckets() -> None:
    items = [
        VitalsLog(id=1, **{'name': 'Vitals Monitor Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Vitals Monitor.'}),
        VitalsLog(id=2, **{'name': 'Vitals Monitor Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Vitals Monitor.'}),
    ]
    summary = VitalsLogAnalytics.summarize(items)
    assert summary["module"] == "vitals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = VitalsLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = VitalsLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = VitalsLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_vitals_exporters() -> None:
    items = [VitalsLog(id=1, **{'name': 'Vitals Monitor Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Vitals Monitor.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Vitals Monitor Record Alpha' in json_text
    assert "# Vitals Monitor Export" in md_text
