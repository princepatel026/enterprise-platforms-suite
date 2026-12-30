"""Analytics and exporter tests for Doctors."""
from __future__ import annotations

from app.analytics.metrics.doctors import DoctorProfileAnalytics
from app.domain.models.doctors import DoctorProfile
from app.infrastructure.exporters.doctors import export_csv, export_json, export_markdown


def test_doctors_analytics_summary_and_buckets() -> None:
    items = [
        DoctorProfile(id=1, **{'name': 'Doctors Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Doctors.'}),
        DoctorProfile(id=2, **{'name': 'Doctors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Doctors.'}),
    ]
    summary = DoctorProfileAnalytics.summarize(items)
    assert summary["module"] == "doctors"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = DoctorProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DoctorProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DoctorProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_doctors_exporters() -> None:
    items = [DoctorProfile(id=1, **{'name': 'Doctors Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Doctors.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Doctors Record Alpha' in json_text
    assert "# Doctors Export" in md_text
