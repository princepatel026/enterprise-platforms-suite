"""Analytics and exporter tests for Patients."""
from __future__ import annotations

from app.analytics.metrics.patients import PatientRecordAnalytics
from app.domain.models.patients import PatientRecord
from app.infrastructure.exporters.patients import export_csv, export_json, export_markdown


def test_patients_analytics_summary_and_buckets() -> None:
    items = [
        PatientRecord(id=1, **{'name': 'Patients Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Patients.'}),
        PatientRecord(id=2, **{'name': 'Patients Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Patients.'}),
    ]
    summary = PatientRecordAnalytics.summarize(items)
    assert summary["module"] == "patients"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = PatientRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PatientRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PatientRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_patients_exporters() -> None:
    items = [PatientRecord(id=1, **{'name': 'Patients Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Patients.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Patients Record Alpha' in json_text
    assert "# Patients Export" in md_text
