"""Analytics and exporter tests for Appointments."""
from __future__ import annotations

from app.analytics.metrics.appointments import AppointmentAnalytics
from app.domain.models.appointments import Appointment
from app.infrastructure.exporters.appointments import export_csv, export_json, export_markdown


def test_appointments_analytics_summary_and_buckets() -> None:
    items = [
        Appointment(id=1, **{'name': 'Appointments Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Appointments.'}),
        Appointment(id=2, **{'name': 'Appointments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Appointments.'}),
    ]
    summary = AppointmentAnalytics.summarize(items)
    assert summary["module"] == "appointments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = AppointmentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AppointmentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AppointmentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_appointments_exporters() -> None:
    items = [Appointment(id=1, **{'name': 'Appointments Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Appointments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Appointments Record Alpha' in json_text
    assert "# Appointments Export" in md_text
