"""Analytics and exporter tests for ICU Logs."""
from __future__ import annotations

from app.analytics.metrics.icu_logs import IcuObservationAnalytics
from app.domain.models.icu_logs import IcuObservation
from app.infrastructure.exporters.icu_logs import export_csv, export_json, export_markdown


def test_icu_logs_analytics_summary_and_buckets() -> None:
    items = [
        IcuObservation(id=1, **{'name': 'ICU Logs Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for ICU Logs.'}),
        IcuObservation(id=2, **{'name': 'ICU Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for ICU Logs.'}),
    ]
    summary = IcuObservationAnalytics.summarize(items)
    assert summary["module"] == "icu_logs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = IcuObservationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IcuObservationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IcuObservationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_icu_logs_exporters() -> None:
    items = [IcuObservation(id=1, **{'name': 'ICU Logs Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for ICU Logs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'ICU Logs Record Alpha' in json_text
    assert "# ICU Logs Export" in md_text
