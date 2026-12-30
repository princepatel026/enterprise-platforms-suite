"""Analytics and exporter tests for Admissions."""
from __future__ import annotations

from app.analytics.metrics.admissions import AdmissionLogAnalytics
from app.domain.models.admissions import AdmissionLog
from app.infrastructure.exporters.admissions import export_csv, export_json, export_markdown


def test_admissions_analytics_summary_and_buckets() -> None:
    items = [
        AdmissionLog(id=1, **{'name': 'Admissions Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Admissions.'}),
        AdmissionLog(id=2, **{'name': 'Admissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Admissions.'}),
    ]
    summary = AdmissionLogAnalytics.summarize(items)
    assert summary["module"] == "admissions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = AdmissionLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AdmissionLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AdmissionLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_admissions_exporters() -> None:
    items = [AdmissionLog(id=1, **{'name': 'Admissions Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Admissions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Admissions Record Alpha' in json_text
    assert "# Admissions Export" in md_text
